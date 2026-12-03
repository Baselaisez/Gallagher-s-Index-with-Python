#!/usr/bin/env python3
"""narration_import.py — from a teacher's phone recordings to narration packs (v368-V). One recording per CHAPTER, read
sentence by sentence with a clear pause between sentences (docs/seslendirme-kilavuzu.md is the reader's page).

    python3 tools/narration_import.py --names [--level 1] [--package ID]   # the file names to use, sentences and minutes per chapter
    python3 tools/narration_import.py --script ID [--chapter N]            # the reading script: the chapter's sentences, numbered
    python3 tools/narration_import.py FOLDER [--out DIR]                   # ALIGN ONLY: report.html + alignment.json; no pack is written
    python3 tools/narration_import.py FOLDER --write [--accept-clean]      # write packs for the chapters a human confirmed
    python3 tools/narration_import.py --selftest                           # synthetic recordings through the whole path

What it does with FOLDER (files named <story-id>-ch<N>.m4a — any of m4a mp3 wav ogg opus webm aac 3gp amr flac):
  1. decodes each file to mono 24 kHz PCM (ffmpeg; a 16-bit WAV is read directly) — the studio's own pack format;
  2. finds the PAUSES: 10 ms frames, the room's noise floor and the voice's level read off the recording itself, a
     pause = at least --min-gap ms (default 350) below the threshold between them;
  3. aligns pauses to SENTENCES by silence + length: with N sentences it needs N−1 cuts; when the reader paused more
     often (a breath at a comma) it picks the N−1 pauses that best fit each sentence's expected share of the time
     (its letters), preferring the longer pauses; with FEWER than N−1 pauses it does not cut at all;
  4. REPORTS — it never guesses silently: every sentence's start, end, length against its expected length, the
     pause after it, and a ⚠ wherever the length does not fit, a longer pause sits inside a sentence than at its end,
     or another cut would fit almost as well. report.html plays each sentence's slice so a human can hear the cuts;
     alignment.json holds the cuts (editable, in ms) and `"confirmed": false` per chapter;
  5. writes a pack ONLY for a chapter whose alignment.json entry says `"confirmed": true` (set it after listening), or
     with --accept-clean for chapters that carry no ⚠ at all. The pack is the studio's: qissa-narration-<story>-ch<N>.zip
     = narration.json + ch<N>.wav — the reader imports it (Settings → Narration studio → Import a pack) to hear it in
     the story at once, and tools/narration_pack.py ships it to everyone. No story file is touched here.
No network. No dependency beyond ffmpeg for compressed formats.
"""
import argparse, array, html, io, json, math, pathlib, random, re, shutil, subprocess, sys, tempfile, warnings, wave, zipfile
from datetime import date

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import narration_generate as G   # packages(), the sendable text — one statement of what a sentence is

try:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        import audioop
except ImportError:   # Python 3.13+: the pure-Python path below
    audioop = None

RATE = 24000
EXTS = (".m4a", ".mp3", ".wav", ".ogg", ".opus", ".webm", ".aac", ".3gp", ".amr", ".flac", ".mp4")
NAME = re.compile(r"^(?P<id>[a-z0-9][a-z0-9-]*?)[-_ ](?:ch|bolum|b)?[-_ ]?(?P<n>\d{1,3})$")
FRAME_MS = 10


# ---------- the shelf ----------
def index():
    """story id → (package dir, manifest)"""
    out = {}
    for pkg in G.packages():
        m = json.loads((pkg / "manifest.json").read_text(encoding="utf-8"))
        out[m["id"]] = (pkg, m)
    return out


def shown(sen):
    """the sentence as the page shows it (stored surface text and punctuation)"""
    parts = []
    for t in sen["tokens"]:
        s = t["surface"]["full"] if isinstance(t["surface"], dict) else t["surface"]
        parts.append(s + (t.get("punctAfter") or ""))
    return " ".join(parts)


def weight(sen):
    """a sentence's expected share of the reading time: its letters (vowel marks are not time), a little for each inner pause"""
    text = G.sendable(sen)
    return max(1, len(re.sub(r"[^ء-ي]", "", text)) + 4 * len(re.findall(r"[،؛:]", text)))


def chapter(pkg, n):
    return json.loads((pkg / "chapters" / f"{n}.json").read_text(encoding="utf-8"))


def title_of(m):
    t = m.get("title")
    return (t.get("ar") if isinstance(t, dict) else t) or m["id"]


# ---------- audio ----------
def decode(path):
    """→ array('h') of mono samples at RATE"""
    p = pathlib.Path(path)
    if p.suffix.lower() == ".wav":
        try:
            with wave.open(str(p)) as w:
                if w.getsampwidth() == 2 and w.getframerate() == RATE and w.getnchannels() == 1:
                    a = array.array("h"); a.frombytes(w.readframes(w.getnframes())); return a
        except wave.Error:
            pass
    if not shutil.which("ffmpeg"):
        sys.exit(f"{p.name}: ffmpeg is needed to decode this file (only 24 kHz mono 16-bit WAV is read without it)")
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(RATE), "-f", "s16le", "-"], capture_output=True)
    if r.returncode != 0 or not r.stdout:
        raise ValueError(f"{p.name}: could not be decoded ({r.stderr.decode('utf-8', 'replace').strip()[:200]})")
    a = array.array("h"); a.frombytes(r.stdout[: len(r.stdout) // 2 * 2])
    if sys.byteorder == "big":
        a.byteswap()
    return a


def envelope(samples):
    """dB per 10 ms frame"""
    n = RATE * FRAME_MS // 1000
    raw, out = samples.tobytes(), []
    for i in range(0, len(samples) - n + 1, n):
        if audioop:
            rms = audioop.rms(raw[2 * i: 2 * (i + n)], 2)
        else:
            fr = samples[i: i + n]; rms = math.sqrt(sum(x * x for x in fr) / n)
        out.append(20 * math.log10(max(rms, 1) / 32768.0))
    return out


def pauses(db, min_gap_ms):
    """→ (speech_start_ms, speech_end_ms, [(start_ms, end_ms)] pauses inside the speech, info)"""
    if not db:
        return None
    s = sorted(db)
    floor, voice = s[int(len(s) * 0.10)], s[int(len(s) * 0.95)]
    info = {"floor_db": round(floor, 1), "voice_db": round(voice, 1)}
    if voice - floor < 12:
        info["error"] = "no clear silence: the voice is less than 12 dB above the room's noise (record closer, in a quieter room)"
        return None, None, [], info
    thr = min(floor + max(6.0, 0.35 * (voice - floor)), voice - 8.0)
    info["threshold_db"] = round(thr, 1)
    quiet = [x < thr for x in db]
    # a click of ≤ 30 ms inside a silence does not end it
    i, n = 0, len(quiet)
    while i < n:
        if not quiet[i]:
            j = i
            while j < n and not quiet[j]:
                j += 1
            if (j - i) * FRAME_MS <= 30 and i > 0 and j < n:
                for k in range(i, j):
                    quiet[k] = True
            i = j
        else:
            i += 1
    runs, i = [], 0
    while i < n:
        if quiet[i]:
            j = i
            while j < n and quiet[j]:
                j += 1
            runs.append((i * FRAME_MS, j * FRAME_MS)); i = j
        else:
            i += 1
    start = runs[0][1] if runs and runs[0][0] == 0 else 0
    end = runs[-1][0] if runs and runs[-1][1] >= n * FRAME_MS else n * FRAME_MS
    inner = [(a, b) for a, b in runs if a > start and b < end and b - a >= min_gap_ms]
    return start, end, inner, info


def align(weights, start, end, gaps, min_gap_ms):
    """Choose len(weights)−1 of the pauses. → dict(status, cuts=[index into gaps], rows=[…], notes=[…])"""
    n, g = len(weights), len(gaps)
    res = {"status": "refused", "cuts": [], "rows": [], "notes": [], "pauses": g, "sentences": n}
    if n == 1:
        res.update(status="clean", rows=[{"a": start, "b": end, "ratio": 1.0, "flags": []}]); return res
    if g < n - 1:
        res["notes"].append(f"{g} pauses of at least {min_gap_ms} ms were found but {n} sentences need {n - 1}: "
                            "some sentences were read without a pause between them (or the pause is shorter than --min-gap). Nothing was cut.")
        return res
    total = sum(weights)
    srt = sorted((b - a for a, b in gaps), reverse=True)
    span = (end - start) - sum(srt[: n - 1])                       # the speaking time if the n−1 longest pauses are the cuts
    exp = [w / total * span for w in weights]

    def seg_cost(a, b, k):                                           # the k-th sentence spoken from a to b
        d = max(b - a, 1)
        return math.log(d / exp[k]) ** 2

    def gap_bonus(j):                                                # a longer pause is likelier a sentence's end
        return -0.15 * min(math.log((gaps[j][1] - gaps[j][0]) / min_gap_ms + 1e-9), 1.5)

    INF = float("inf")
    # f[k][j]: best cost with cut k (0-based, ends sentence k) at pause j
    f = [[INF] * g for _ in range(n - 1)]; back = [[-1] * g for _ in range(n - 1)]
    for j in range(g):
        f[0][j] = seg_cost(start, gaps[j][0], 0) + gap_bonus(j)
    for k in range(1, n - 1):
        for j in range(k, g):
            best, arg = INF, -1
            for i in range(k - 1, j):
                if f[k - 1][i] == INF:
                    continue
                c = f[k - 1][i] + seg_cost(gaps[i][1], gaps[j][0], k)
                if c < best:
                    best, arg = c, i
            if arg >= 0:
                f[k][j] = best + gap_bonus(j); back[k][j] = arg
    best, arg = INF, -1
    for j in range(n - 2, g):
        if f[n - 2][j] == INF:
            continue
        c = f[n - 2][j] + seg_cost(gaps[j][1], end, n - 1)
        if c < best:
            best, arg = c, j
    cuts = [arg]
    for k in range(n - 2, 0, -1):
        cuts.append(back[k][cuts[-1]])
    cuts.reverse()
    bounds = [start] + [x for j in cuts for x in gaps[j]] + [end]   # a0, b0, a1, b1, …
    segs = [(bounds[2 * k], bounds[2 * k + 1]) for k in range(n)]
    spoken = sum(b - a for a, b in segs)
    rows, chosen = [], set(cuts)
    for k, (a, b) in enumerate(segs):
        ratio = ((b - a) / spoken) / (weights[k] / total)
        flags = []
        if ratio < 0.55 or ratio > 1.8:
            flags.append("length: %.2f× what its letters predict" % ratio)
        inside = [gaps[j][1] - gaps[j][0] for j in range(g) if j not in chosen and gaps[j][0] >= a and gaps[j][1] <= b]
        after = (gaps[cuts[k]][1] - gaps[cuts[k]][0]) if k < n - 1 else None
        if after is not None and inside and max(inside) > after:
            flags.append("a longer pause (%d ms) inside this sentence than at its end (%d ms)" % (max(inside), after))
        rows.append({"a": a, "b": b, "ratio": round(ratio, 2), "pause_after": after, "inner_pauses": len(inside), "flags": flags})
    # could a neighbouring pause serve as this cut almost as well?
    for k in range(n - 1):
        lo, hi = segs[k][0], segs[k + 1][1]
        here = seg_cost(lo, gaps[cuts[k]][0], k) + seg_cost(gaps[cuts[k]][1], hi, k + 1) + gap_bonus(cuts[k])
        for j in range(g):
            if j in chosen or gaps[j][0] <= lo or gaps[j][1] >= hi:
                continue
            alt = seg_cost(lo, gaps[j][0], k) + seg_cost(gaps[j][1], hi, k + 1) + gap_bonus(j)
            if alt - here < 0.08:
                rows[k]["flags"].append("ambiguous end: the pause at %.1f s would fit almost as well" % (gaps[j][0] / 1000)); break
    res.update(cuts=cuts, rows=rows, status="review" if any(r["flags"] for r in rows) else "clean")
    if g > n - 1:
        res["notes"].append(f"{g} pauses for {n} sentences: {g - (n - 1)} were taken as breaths inside a sentence.")
    return res


def slices(rows, total_ms, pad=120):
    """each sentence's [startMs, endMs] with a little air, never overlapping"""
    out = []
    for k, r in enumerate(rows):
        a = max(0, r["a"] - pad, (rows[k - 1]["b"] + r["a"]) // 2 if k else 0)
        b = min(total_ms, r["b"] + pad, (r["b"] + rows[k + 1]["a"]) // 2 if k + 1 < len(rows) else total_ms)
        out.append([int(a), int(b)])
    return out


def analyse(path, sens, min_gap_ms):
    samples = decode(path)
    total_ms = len(samples) * 1000 // RATE
    start, end, gaps, info = pauses(envelope(samples), min_gap_ms)
    weights = [weight(s) for s in sens]
    if "error" in info:
        res = {"status": "refused", "cuts": [], "rows": [], "notes": [info["error"]], "pauses": 0, "sentences": len(sens)}
    else:
        res = align(weights, start, end, gaps, min_gap_ms)
    res.update(durationMs=total_ms, level=info, gaps=[list(x) for x in gaps])
    if res["rows"]:
        for r, sp, s in zip(res["rows"], slices(res["rows"], total_ms), sens):
            r["id"], r["audio"] = s["id"], sp
    return samples, res


def wav_bytes(samples):
    out = io.BytesIO()
    with wave.open(out, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE)
        a = samples if sys.byteorder == "little" else array.array("h", samples)
        if sys.byteorder == "big":
            a.byteswap()
        w.writeframes(a.tobytes())
    return out.getvalue()


def write_pack(outdir, pid, n, samples, spans, ids, reader):
    man = {"package": pid, "chapter": n, "audioFile": f"ch{n}.wav", "reader": reader, "recorded": date.today().isoformat(),
           "format": "wav", "sampleRate": RATE, "durationMs": len(samples) * 1000 // RATE,
           "sentences": [{"id": i, "audio": sp} for i, sp in zip(ids, spans)]}
    path = pathlib.Path(outdir) / f"qissa-narration-{pid}-ch{n}.zip"
    with zipfile.ZipFile(path, "w", zipfile.ZIP_STORED) as z:
        z.writestr("narration.json", json.dumps(man, ensure_ascii=False, indent=1))
        z.writestr(man["audioFile"], wav_bytes(samples))
    return path


# ---------- the report ----------
def fmt(ms):
    return "%d:%04.1f" % (ms // 60000, (ms % 60000) / 1000)


def report_html(entries, folder):
    E = html.escape
    out = ["<!doctype html><meta charset='utf-8'><title>Qissa — seslendirme hizalaması / narration alignment</title>",
           "<style>body{font:15px/1.5 system-ui,sans-serif;margin:1.2rem;max-width:60rem}table{border-collapse:collapse;width:100%}"
           "td,th{border-bottom:1px solid #ccc;padding:.35rem .5rem;text-align:start;vertical-align:top}.ar{font-size:1.25rem;direction:rtl;text-align:right}"
           ".w{color:#a40000;font-weight:600}.ok{color:#08653a}button{min-width:44px;min-height:44px}h2{margin-top:2rem}</style>",
           "<h1>Hizalama raporu — alignment report</h1>",
           "<p>Her cümlenin ▶ düğmesi yalnızca o cümlenin dilimini çalar. Kesimler doğruysa <code>alignment.json</code> içinde o bölümün "
           "<code>\"confirmed\"</code> alanını <code>true</code> yapın; sonra <code>python3 tools/narration_import.py KLASÖR --write</code>. "
           "Bir kesim yanlışsa <code>audio</code> değerlerini (ms) düzeltin ya da bölümü yeniden kaydedin. ⚠ = makinenin emin olmadığı yer.</p>",
           "<p>Each ▶ plays that sentence's slice only. If the cuts are right, set the chapter's <code>\"confirmed\": true</code> in "
           "<code>alignment.json</code>, then run with <code>--write</code>. Nothing was written and nothing is guessed silently.</p>"]
    for e in entries:
        r, key = e["result"], f"{e['package']}-ch{e['chapter']}"
        cls = "ok" if r["status"] == "clean" else "w"
        out.append(f"<h2 id='{E(key)}'>{E(e['title'])} · {E(e['package'])} · bölüm / chapter {e['chapter']} — <span class='{cls}'>{E(r['status'])}</span></h2>")
        out.append(f"<p>{E(e['file'])} · {fmt(r['durationMs'])} · {r['sentences']} cümle / sentences · {r['pauses']} duraklama / pauses · "
                   f"gürültü / noise {r['level'].get('floor_db')} dB, ses / voice {r['level'].get('voice_db')} dB</p>")
        for note in r["notes"]:
            out.append(f"<p class='w'>⚠ {E(note)}</p>")
        if not r["rows"]:
            continue
        src = E(str(pathlib.Path(e["file"])))
        out.append(f"<audio id='a-{E(key)}' src='{src}' preload='none'></audio><table><tr><th>#</th><th>▶</th><th>cümle / sentence</th><th>başlangıç–bitiş</th><th>uzunluk ×</th><th>sonraki duraklama</th><th>⚠</th></tr>")
        for k, (row, text) in enumerate(zip(r["rows"], e["texts"])):
            a, b = row["audio"]
            out.append(f"<tr><td>{k + 1}</td><td><button onclick=\"P('a-{E(key)}',{a},{b})\">▶</button></td><td class='ar' lang='ar'>{E(text)}</td>"
                       f"<td>{fmt(a)}–{fmt(b)}</td><td>{row['ratio']}</td><td>{'' if row.get('pause_after') is None else str(row['pause_after']) + ' ms'}</td>"
                       f"<td class='w'>{E('; '.join(row['flags']))}</td></tr>")
        out.append("</table>")
    out.append("<script>let T=null;function P(id,a,b){const x=document.getElementById(id);clearTimeout(T);x.currentTime=a/1000;x.play();"
               "T=setTimeout(()=>x.pause(),b-a);}</script>")
    return "\n".join(out)


# ---------- commands ----------
def cmd_names(a):
    idx = index()
    rows = []
    for pid, (pkg, m) in sorted(idx.items(), key=lambda kv: (kv[1][1].get("level") or 0, kv[0])):
        if a.package and pid != a.package:
            continue
        if a.level and (m.get("level") or 0) != a.level:
            continue
        for ch in m.get("chapters", []):
            sens = chapter(pkg, ch["n"])["sentences"]
            letters = sum(len(re.sub(r"[^ء-ي]", "", G.sendable(s))) for s in sens)
            rows.append((f"{pid}-ch{ch['n']}.m4a", m.get("level") or "", title_of(m), len(sens), letters / 10 / 60))
    print(f"{'dosya adı / file name':58} {'sv':>2} {'cümle':>5} {'~dk':>5}  başlık")
    for name, lv, title, n, mins in rows:
        print(f"{name:58} {lv:>2} {n:>5} {mins:>5.1f}  {title}")
    print(f"\n{len(rows)} bölüm / chapters, ≈ {sum(r[4] for r in rows):.0f} dakika / minutes (10 harf/sn — sakin bir okuyuş).")
    return 0


def cmd_script(a):
    idx = index()
    if a.script not in idx:
        sys.exit(f"no story with id {a.script!r} (see --names)")
    pkg, m = idx[a.script]
    for ch in m.get("chapters", []):
        if a.chapter and ch["n"] != a.chapter:
            continue
        sens = chapter(pkg, ch["n"])["sentences"]
        print(f"\n=== {title_of(m)} — {a.script}-ch{ch['n']}.m4a — {len(sens)} cümle ===\n")
        for k, s in enumerate(sens, 1):
            print(f"{k:>3}. {shown(s)}")
    return 0


def find_recordings(folder):
    out = []
    for p in sorted(pathlib.Path(folder).rglob("*")):
        if p.is_file() and p.suffix.lower() in EXTS:
            stem = p.stem.lower()
            m = NAME.match(stem) or (NAME.match(p.parent.name.lower() + "-" + stem) if stem.isdigit() else None)
            out.append((p, m.group("id") if m else None, int(m.group("n")) if m else None))
    return out


def cmd_folder(a):
    folder = pathlib.Path(a.folder)
    if not folder.is_dir():
        sys.exit(f"{folder} is not a folder")
    outdir = pathlib.Path(a.out) if a.out else folder
    outdir.mkdir(parents=True, exist_ok=True)
    idx, entries, skipped = index(), [], []
    ajson = outdir / "alignment.json"
    prior = {}
    if ajson.is_file():
        try:
            prior = {f"{c['package']}-ch{c['chapter']}": c for c in json.loads(ajson.read_text(encoding="utf-8")).get("chapters", [])}
        except (ValueError, KeyError):
            prior = {}
    for p, pid, n in find_recordings(folder):
        if pid is None:
            skipped.append(f"{p.name}: the name is not <story-id>-ch<N> (see --names)"); continue
        if pid not in idx:
            skipped.append(f"{p.name}: no story with id {pid!r} on the shelf"); continue
        pkg, m = idx[pid]
        if not any(c.get("n") == n for c in m.get("chapters", [])):
            skipped.append(f"{p.name}: {pid} has no chapter {n}"); continue
        sens = chapter(pkg, n)["sentences"]
        try:
            samples, res = analyse(p, sens, a.min_gap)
        except ValueError as e:
            skipped.append(str(e)); continue
        key = f"{pid}-ch{n}"
        old = prior.get(key)
        confirmed = False
        if old and old.get("file") == str(p.relative_to(folder)) and old.get("durationMs") == res["durationMs"]:
            confirmed = bool(old.get("confirmed"))
            got = [s.get("audio") for s in old.get("sentences", [])]
            if len(got) == len(sens) and all(isinstance(x, list) and len(x) == 2 for x in got) and res["rows"]:
                for r, sp in zip(res["rows"], got):          # a human's corrected cuts are kept
                    r["audio"] = [int(sp[0]), int(sp[1])]
            elif len(got) == len(sens) and all(isinstance(x, list) and len(x) == 2 for x in got):
                res["rows"] = [{"id": s["id"], "audio": [int(sp[0]), int(sp[1])], "ratio": None, "flags": ["cuts given by hand"]} for s, sp in zip(sens, got)]
        entries.append({"package": pid, "chapter": n, "title": title_of(m), "file": str(p.relative_to(folder)), "result": res,
                        "texts": [shown(s) for s in sens], "ids": [s["id"] for s in sens], "confirmed": confirmed, "samples": samples})
    doc = {"note": "Listen in report.html; set \"confirmed\": true for a chapter whose cuts are right (edit a sentence's audio [startMs, endMs] to move a cut), then run with --write.",
           "minGapMs": a.min_gap, "chapters": [{"package": e["package"], "chapter": e["chapter"], "file": e["file"], "status": e["result"]["status"],
                                              "confirmed": e["confirmed"], "durationMs": e["result"]["durationMs"], "notes": e["result"]["notes"],
                                              "sentences": [{"id": r["id"], "audio": r["audio"], "ratio": r.get("ratio"), "flags": r.get("flags", [])} for r in e["result"]["rows"]]}
                                             for e in entries]}
    ajson.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    rel = lambda e: dict(e, file=str((folder / e["file"]).resolve().relative_to(outdir.resolve())) if outdir.resolve() in (folder / e["file"]).resolve().parents else str((folder / e["file"]).resolve()))
    (outdir / "report.html").write_text(report_html([rel(e) for e in entries], folder), encoding="utf-8")
    print(f"{'recording':46} {'status':8} {'sent':>4} {'pauses':>6} {'⚠':>3}  confirmed")
    for e in entries:
        r = e["result"]
        print(f"{e['file'][:46]:46} {r['status']:8} {r['sentences']:>4} {r['pauses']:>6} {sum(1 for x in r['rows'] if x.get('flags')):>3}  {'yes' if e['confirmed'] else 'no'}")
        for note in r["notes"]:
            print("    ⚠", note)
        for k, x in enumerate(r["rows"], 1):
            for fl in x.get("flags", []):
                print(f"    ⚠ sentence {k} ({x['id']}): {fl}")
    for s in skipped:
        print("skipped —", s)
    print(f"\nreport: {outdir / 'report.html'}\ncuts:   {ajson}")
    wrote = 0
    if a.write:
        for e in entries:
            r = e["result"]
            ok = e["confirmed"] or (a.accept_clean and r["status"] == "clean")
            if not ok or not r["rows"]:
                print(f"not written — {e['package']} ch{e['chapter']}: " + ("no cuts" if not r["rows"] else "not confirmed in alignment.json" + ("" if r["status"] == "clean" else " (and it carries ⚠)")))
                continue
            spans = [x["audio"] for x in r["rows"]]
            if any(not (sp[0] < sp[1]) for sp in spans) or any(spans[k][0] < spans[k - 1][1] for k in range(1, len(spans))) or spans[-1][1] > r["durationMs"] + 5:
                print(f"not written — {e['package']} ch{e['chapter']}: the cuts overlap or run past the recording"); continue
            path = write_pack(outdir, e["package"], e["chapter"], e["samples"], spans, e["ids"], a.reader)
            wrote += 1
            print(f"wrote {path}  →  python3 tools/narration_pack.py {path} --check")
    else:
        print("no pack was written (alignment only). Listen, confirm in alignment.json, then run again with --write.")
    return 0 if entries or not skipped else 1


def tone(ms, hz=180, amp=9000):
    n = RATE * ms // 1000
    return array.array("h", (int(amp * math.sin(2 * math.pi * hz * i / RATE) * min(1.0, i / 240, (n - i) / 240)) for i in range(n)))


def hush(ms, rnd, amp=40):
    return array.array("h", (rnd.randint(-amp, amp) for _ in range(RATE * ms // 1000)))


def cmd_selftest(a):
    """Synthetic «readings» of a real chapter: a tone as long as each sentence's letters predict, pauses between.
    Proves: clean pauses → every cut within 30 ms and a valid pack; breaths inside sentences → still the right cuts;
    a missing pause → refused, nothing cut; a long pause inside a sentence → ⚠, not written without confirmation."""
    idx = index()
    pid = a.package or next(p for p, (pkg, m) in sorted(idx.items()) if (m.get("level") or 9) == 1 and 5 <= len(chapter(pkg, m["chapters"][0]["n"])["sentences"]) <= 40)
    pkg, m = idx[pid]; n = m["chapters"][0]["n"]; sens = chapter(pkg, n)["sentences"]
    rnd, out = random.Random(368), {"package": pid, "chapter": n, "sentences": len(sens)}
    with tempfile.TemporaryDirectory() as td:
        td = pathlib.Path(td)

        def make(name, breaths=False, drop=None, long_inner=None):
            s, truth = hush(600, rnd), []
            for k, sen in enumerate(sens):
                ms = int(weight(sen) * 90 * rnd.uniform(0.9, 1.1))
                a0 = len(s) * 1000 // RATE
                if (breaths and k % 3 == 1 and ms > 1500) or long_inner == k:
                    s += tone(ms // 2); s += hush(1500 if long_inner == k else 380, rnd); s += tone(ms - ms // 2)
                else:
                    s += tone(ms)
                truth.append((a0, len(s) * 1000 // RATE))
                s += hush(60 if drop == k else rnd.randint(750, 1000), rnd)
            d = td / name; d.mkdir()
            (d / f"{pid}-ch{n}.wav").write_bytes(wav_bytes(s))
            return d, truth

        def run(d, *extra):
            r = subprocess.run([sys.executable, __file__, str(d), *extra], capture_output=True, text=True)
            return r, json.loads((d / "alignment.json").read_text(encoding="utf-8"))["chapters"][0]

        d, truth = make("clean")
        r, c = run(d)
        err = max(max(abs(s["audio"][0] - t[0]), abs(s["audio"][1] - t[1])) for s, t in zip(c["sentences"], truth)) if c["sentences"] else None
        out["clean"] = {"status": c["status"], "max_cut_error_ms": err, "written_without_confirmation": bool(list(d.glob("*.zip"))), "report": (d / "report.html").is_file()}
        r, c = run(d, "--write"); out["clean"]["written_unconfirmed_with_write"] = bool(list(d.glob("*.zip")))
        r, c = run(d, "--write", "--accept-clean"); packs = list(d.glob("*.zip")); out["clean"]["pack"] = bool(packs)
        if packs:
            chk = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("narration_pack.py")), str(packs[0]), "--check"], capture_output=True, text=True)
            out["clean"]["pack_check"] = chk.stdout.strip().split("\n")[0][:120]; out["clean"]["pack_ok"] = chk.returncode == 0
        d, truth = make("breaths", breaths=True)
        r, c = run(d)
        err = max(max(abs(s["audio"][0] - t[0]), abs(s["audio"][1] - t[1])) for s, t in zip(c["sentences"], truth)) if c["sentences"] else None
        out["breaths"] = {"status": c["status"], "max_cut_error_ms": err, "flags": sum(1 for s in c["sentences"] if s["flags"])}
        d, truth = make("nopause", drop=len(sens) // 2)
        r, c = run(d, "--write", "--accept-clean")
        out["missing_pause"] = {"status": c["status"], "cuts": len(c["sentences"]), "pack": bool(list(d.glob("*.zip")))}
        d, truth = make("inner", long_inner=len(sens) // 2)
        r, c = run(d, "--write", "--accept-clean")
        out["long_inner_pause"] = {"status": c["status"], "flags": sum(1 for s in c["sentences"] if s["flags"]), "pack": bool(list(d.glob("*.zip")))}
        # a human confirms the flagged chapter after listening: now it is written
        doc = json.loads((d / "alignment.json").read_text(encoding="utf-8")); doc["chapters"][0]["confirmed"] = True
        (d / "alignment.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
        r, c = run(d, "--write"); out["long_inner_pause"]["pack_after_confirmation"] = bool(list(d.glob("*.zip")))
    ok = (out["clean"]["status"] == "clean" and out["clean"]["max_cut_error_ms"] is not None and out["clean"]["max_cut_error_ms"] <= 130
          and not out["clean"]["written_without_confirmation"] and not out["clean"]["written_unconfirmed_with_write"] and out["clean"].get("pack_ok")
          and out["breaths"]["max_cut_error_ms"] is not None and out["breaths"]["max_cut_error_ms"] <= 130
          and out["missing_pause"]["status"] == "refused" and not out["missing_pause"]["pack"] and out["missing_pause"]["cuts"] == 0
          and out["long_inner_pause"]["status"] == "review" and not out["long_inner_pause"]["pack"] and out["long_inner_pause"]["pack_after_confirmation"])
    out["ok"] = bool(ok)
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("folder", nargs="?", help="a folder of recordings named <story-id>-ch<N>.<ext>")
    ap.add_argument("--names", action="store_true", help="print the file names to record, per story and chapter")
    ap.add_argument("--script", metavar="ID", help="print a story's reading script")
    ap.add_argument("--level", type=int); ap.add_argument("--package"); ap.add_argument("--chapter", type=int)
    ap.add_argument("--out", help="where report.html, alignment.json and the packs go (default: the folder itself)")
    ap.add_argument("--min-gap", type=int, default=350, help="the shortest silence (ms) that can end a sentence (default 350)")
    ap.add_argument("--write", action="store_true", help="write packs for chapters confirmed in alignment.json")
    ap.add_argument("--accept-clean", action="store_true", help="with --write: also write chapters whose alignment carries no ⚠ (your decision, said here)")
    ap.add_argument("--reader", default="", help="the reader's name, stored in the pack")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return cmd_selftest(a)
    if a.names:
        return cmd_names(a)
    if a.script:
        return cmd_script(a)
    if not a.folder:
        ap.print_help(); return 2
    return cmd_folder(a)


if __name__ == "__main__":
    sys.exit(main())
