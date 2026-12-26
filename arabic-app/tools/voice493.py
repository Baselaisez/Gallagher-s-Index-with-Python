#!/usr/bin/env python3
"""voice493.py — the place for ONE human voice (v493-SES): from a sheet of paper to a button, and back to nothing.

    python3 tools/voice493.py --list                     # content/voice493.json: every text to read gets a number that never changes again
    python3 tools/voice493.py --sheet [FILE]             # the recording sheet (docs/ses-kayit-sayfasi.html): print it, read from it
    python3 tools/voice493.py --import FOLDER --out WORK # cut, trim, even, name, check → WORK/clips, WORK/dinle.html
    python3 tools/voice493.py --pack WORK --verdict karar.json --speaker "NAME" --signed YYYY-MM-DD [--show-name]
    python3 tools/voice493.py --withdraw all|N,N,…       # the recordings leave the app again (the speaker may take his leave back)
    python3 tools/voice493.py --check                    # the list, the sheet and the packed files agree with today's texts; exit 1 if not
    python3 tools/voice493.py --selftest                 # made-up tones through the whole chain in a scratch copy, and back to nothing

What is read: the ten parts of the first serial (Kelile, 98 sentences), the rows of the lessons (content/lessons491.json) and the words of
the first steps (content/first_steps.json). No verse, no hadith: a text content/rules/verse_sentences.json lists is refused.
FOLDER holds one file a number («12.m4a») or a long take of numbers in the sheet's order («12-21.m4a»: one text, a pause, the next text).
Nothing ships by itself: a clip goes into the app only when a SECOND person has heard that very file and pressed «doğru» on it, and the
speaker's signed leave has a date. The page finds a clip by the letters and vowels of the text it stands beside: if the text changes, the button goes.
No synthetic voice anywhere. No network. ffmpeg cuts and packs (the page itself needs nothing).
"""
import argparse, array, base64, hashlib, html, importlib.util, json, math, os, pathlib, random, re, shutil, subprocess, sys, tempfile, unicodedata
from datetime import date, timedelta

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import narration_import as NI   # decode, envelope, pauses, align: the same ear as the chapter recordings

ROOT = pathlib.Path(os.environ.get("QISSA_VOICE493_ROOT") or HERE.parent)   # (the self-test works on a copy)
LIST, SHEET, CLIPS = ROOT / "content/voice493.json", ROOT / "docs/ses-kayit-sayfasi.html", ROOT / "prototype/narration/hoca"
RATE, TARGET, PEAK = NI.RATE, -20.0, -1.5
SERIAL = [f"kalila-{n:02d}" for n in range(1, 11)]
FILE = re.compile(r"^0*(\d{1,4})(?:\s*[-_–]\s*0*(\d{1,4}))?$")


# ---------- the texts ----------
def norm(t):
    """letters and vowels, one space between words: what the page and this tool both compare"""
    return re.sub(r" +", " ", re.sub("[^\u0621-\u063A\u0641-\u0652\u0670\u0671 ]", "", unicodedata.normalize("NFC", t))).strip()


def key(t):
    """FNV-1a, 32 bits, over the UTF-16 units of norm(t) — Ses493.key() in the page is the same"""
    h = 2166136261
    for c in norm(t):
        h = ((h ^ ord(c)) * 16777619) & 0xFFFFFFFF
    return f"{h:08x}"


def verses():
    """{story: {chapter: "s1 s2 …"}}: the sentences that hold a verse; a story the list does not know has not been read for verses"""
    return json.loads((ROOT / "content/rules/verse_sentences.json").read_text(encoding="utf-8"))["st"]


_KNOWN = {}


def verse_in(t):
    """why a text is not read here, or "": the signs of a verse, the words that announce one, or three words in a row that stand so in a verse the
    library is known to hold (verse_sentences.json names those sentences). A net, not a proof: a verse the library never quotes passes it, and the two people who read the sheet do not"""
    import verse_sentences as VS
    if re.search("[\u06DD\uFD3E\uFD3F]", t): return "the signs of a verse"
    w = [x for x in map(VS.bare, t.split()) if x]; b = " ".join(w)
    if re.search(r"(^| )(قال|يقول|قوله) (الله|تعالي)( |$)", b): return "words that announce a verse"
    if "g" not in _KNOWN:
        g, held = set(), verses(); pk = {p.name: p for d in ("samples", "user-uploads") for p in ((ROOT / "content" / d).iterdir() if (ROOT / "content" / d).is_dir() else ())}
        for pid, chs in held.items():
            for n, ids in (chs or {}).items():
                f = pk.get(pid, ROOT) / "chapters" / f"{n}.json"
                for sen in json.loads(f.read_text(encoding="utf-8"))["sentences"] if f.is_file() else ():
                    if sen["id"] in str(ids).split(): v = VS.words(sen); g |= {tuple(v[i:i + 3]) for i in range(len(v) - 2)}
        _KNOWN["g"] = g
    hit = next((" ".join(w[i:i + 3]) for i in range(len(w) - 2) if tuple(w[i:i + 3]) in _KNOWN["g"]), "")
    return f"«{hit}» stands in a verse" if hit else ""


def same_man(a, b):
    f = lambda x: re.sub(r"\s+", " ", "".join(c for c in unicodedata.normalize("NFKD", x).casefold() if not unicodedata.combining(c)).replace("ı", "i")).strip()
    return f(a) == f(b)


def lessons():
    spec = importlib.util.spec_from_file_location("lessons491", HERE / "lessons491.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.resolved(json.loads((ROOT / "content/lessons491.json").read_text(encoding="utf-8")))


def wanted():
    """→ [(section title, [(text as shown, place)])] in the order of reading"""
    out = []
    held = verses()
    pkgs = {p.name: p for p in (ROOT / "content/samples").iterdir() if p.is_dir()}
    for s in SERIAL:
        pid = next(k for k in sorted(pkgs) if k.startswith(s + "-")); m = json.loads((pkgs[pid] / "manifest.json").read_text(encoding="utf-8"))
        rows = []
        if pid not in held: sys.exit(f"{pid}: not read for verses yet (tools/verse_sentences.py)")
        for ch in m["chapters"]:
            for sen in json.loads((pkgs[pid] / "chapters" / f"{ch['n']}.json").read_text(encoding="utf-8"))["sentences"]:
                if sen["id"] in re.findall(r"s\d+", str(held[pid].get(str(ch["n"]), ""))):
                    sys.exit(f"{pid} {sen['id']}: holds a verse; it is not read here")
                rows.append((NI.shown(sen), f"{pid}/{sen['id']}"))
        out.append((f"Kelile · {int(s[-2:])}. bölüm: {m['title']['tr'].split(':', 1)[-1].strip()}", rows))
    plain = lambda ar: " ".join(x[0] for x in ar).replace("[", "").replace("]", "")
    for u in lessons()["units"]:
        for s in u["sittings"]:
            rows = [(plain(s["rule"]["ar"]), s["id"] + "/kaide")] + [(plain(w["ar"]), f"{s['id']}/satır {i}") for i, w in enumerate(s["worked"], 1)]
            rows += [(t, f"{s['id']}/cetvel {i}") for i, t in enumerate((s.get("table") or {}).get("rows", []), 1)]
            out.append((f"Dersler · {s['tr']}", rows))
    F = json.loads((ROOT / "content/first_steps.json").read_text(encoding="utf-8")); W = F["words"]
    for st in F["steps"]:
        rows = []
        for it in st["items"]:
            ref = it.get("f") or it.get("w") or ""; m = re.match(r"\$([a-z]+)\d+", ref)
            for w in (st["pool"][m.group(1)] if m else [None]):
                r = re.sub(r"^\$\w+", w, ref) if m else ref
                if it["k"] == "see": rows.append((W[r]["ar"], st["id"]))
                elif it["k"] == "say": rows += [(W[r][x], st["id"]) for x in (("near", "far") if it.get("far") is not None else ("near",))]
                elif it["k"] == "card": rows.append((F["forms"][r]["ar"], st["id"]))
        if rows: out.append((f"İlk adımlar · {st['tr']}", rows))
    seen, res = set(), []
    for title, rows in out:   # a text said once is said for every place it stands in
        keep = []
        for t, at in rows:
            if norm(t) and norm(t) not in seen:
                if verse_in(t): sys.exit(f"{at}: {t}: {verse_in(t)}; a verse is not read here")
                seen.add(norm(t)); keep.append((t, at))
        if keep: res.append((title, keep))
    return res


def load():
    if LIST.is_file():
        return json.loads(LIST.read_text(encoding="utf-8"))
    return {"note": "(v493-SES) the texts one human voice reads, each with a number that is never given again, and the recordings that a second person has heard and passed (none yet: `passed` is empty and the page shows nothing). Written by tools/voice493.py; not by hand.",
            "review": "pending-scholarly-review", "speaker": None, "items": [], "passed": {}}


def save(d):
    LIST.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def cmd_list(_=None):
    d = load(); have = {i["k"]: i for i in d["items"]}; n = max([i["n"] for i in d["items"]], default=0); new = 0
    for title, rows in wanted():
        for t, at in rows:
            k = key(t)
            if k in have:
                if norm(have[k]["t"]) != norm(t): sys.exit(f"two texts with one key: {t} / {have[k]['t']}")
                have[k].update(t=t, at=at); continue
            n += 1; new += 1; it = {"n": n, "k": k, "t": t, "at": at}; have[k] = it; d["items"].append(it)
    save(d); print(f"{LIST.name}: {len(d['items'])} texts, {new} new, {len(d['passed'])} passed"); return d


def by_no(d):
    return {i["n"]: i for i in d["items"]}


def today(d):
    """the numbers as they stand on today's sheet, from its first row to its last: a new lesson's texts stand in the middle with high numbers, and the number of a text that is gone stands nowhere"""
    num = {i["k"]: i["n"] for i in d["items"]}; return [num[key(t)] for _, r in wanted() for t, _ in r if key(t) in num]


# ---------- the sheet ----------
LEAVE = ["Okuduğum metinlerin ses kayıtlarını Qissa adlı ücretsiz Arapça okuma uygulamasında yayımlanmak üzere veriyorum.",
         "Kayıtlar kesilebilir, sesi dengelenebilir ve cümle cümle çalınabilir. Sesimden yapay ses üretilmez; kayıtlar bir makineye ses öğretmek için kullanılmaz.",
         "Kayıtlar satılmaz ve reklamda kullanılmaz. Başka bir yerde kullanılacaksa önce bana sorulur.",
         "Bu izni istediğim zaman yazıyla geri alabilirim. O zaman kayıtlar uygulamanın sonraki sürümünden çıkarılır."]
CSS = """@page{size:A4;margin:16mm 15mm 18mm}*{box-sizing:border-box}
body{font:15px/1.55 "Noto Sans",system-ui,-apple-system,"Segoe UI",sans-serif;color:#1c1a16;background:#fff;margin:0 auto;max-width:760px;padding:20px}
h1{font-size:28px;line-height:1.2;margin:0 0 4px}h2{font-size:18px;margin:26px 0 8px}h3{font-size:17px;margin:30px 0 2px;padding-bottom:6px;border-bottom:2px solid #1c1a16;display:flex;justify-content:space-between;gap:12px;break-after:avoid}
h3 small{font-weight:400;font-size:13px;white-space:nowrap}p{margin:0 0 10px;max-width:66ch}ol,ul{margin:0 0 10px;padding-inline-start:22px;max-width:66ch}li{margin:0 0 6px}
.sub{color:#5b564c;margin-bottom:18px}code{font:600 14px ui-monospace,monospace;background:#f3f0e8;padding:1px 6px;border-radius:4px}
.row{display:grid;grid-template-columns:44px 1fr;gap:14px;align-items:baseline;padding:11px 0;border-bottom:1px solid #d9d4c7;break-inside:avoid}
.row b{font-size:19px;font-variant-numeric:tabular-nums}.row p{margin:0;max-width:none;font:30px/1.95 "Qissa Naskh","Noto Naskh Arabic","Amiri","Scheherazade New",serif;direction:rtl;text-align:right}
.page{break-after:page}.form{border:1px solid #1c1a16;border-radius:8px;padding:16px 18px;margin-top:10px;break-inside:avoid}.line{display:grid;grid-template-columns:150px 1fr;gap:10px;margin-top:16px}.line i{border-bottom:1px solid #1c1a16;min-height:26px}
.box{display:inline-block;width:15px;height:15px;border:1.5px solid #1c1a16;border-radius:3px;vertical-align:-2px;margin-inline-end:8px}.draft{font-size:13px;color:#5b564c}
.part{break-before:page}.part:nth-of-type(3){break-before:auto}@media(max-width:480px){body{padding:16px}.row{grid-template-columns:36px 1fr;gap:8px}.row p{font-size:25px}.line{grid-template-columns:1fr;gap:2px}}"""


def face():
    """the reader's own naskh inside the page: the sheet is sent and printed alone, and a strange font puts the vowels in the wrong place"""
    f = next((HERE.parent / "prototype/fonts").glob("noto-naskh-arabic-400-*.woff2"), None)
    return f'@font-face{{font-family:"Qissa Naskh";src:url(data:font/woff2;base64,{base64.b64encode(f.read_bytes()).decode()}) format("woff2")}}' if f else ""


def sheet_html(d):
    E, N = html.escape, by_no(d); num = {i["k"]: i["n"] for i in d["items"]}; W = wanted(); total = sum(len(r) for _, r in W)
    letters = sum(len(re.sub("[^\u0621-\u064A]", "", t)) for _, r in W for t, _ in r); mins = round(letters / 9 / 60 + total * 1.5 / 60)
    o = [f'<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Qissa · kayıt sayfası</title><style>{face()}{CSS}</style>',
         f'<section class="page"><h1>Kayıt sayfası</h1><p class="sub">Qissa için {total} kısa metin: Kelile dizisinin on bölümü ve derslerin satırları. Okuması yaklaşık {mins} dakika sürer. Bir günde bitmesi gerekmez.</p>',
         '<h2>Oda ve telefon</h2><ol><li>Sessiz bir oda seçin. Pencere kapalı, vantilatör kapalı olsun. Halı ve perde yankıyı azaltır.</li><li>Telefonu uçak moduna alın ve masaya koyun. Ağzınızla arası bir karış (15–20 cm) olsun. Kayıt bitene kadar yerini değiştirmeyin.</li><li>Önce beş saniye deneyin, kulaklıkla dinleyin. Ses çatlıyorsa telefonu biraz uzaklaştırın.</li></ol>',
         '<h2>Nasıl okunur</h2><ol><li>Harekeleri yazıldığı gibi okuyun. Acele etmeyin. Cümle sonunda durup durmamak size kalmış; hepsinde aynı olsun.</li><li>Yalnız Arapça metni okuyun. Numarayı, başlığı, besmeleyi kayda katmayın.</li><li>Yanlış okursanız o kaydı silin ve baştan okuyun. Uzun kayıtta da öyle yapın; bir bölüm bir dakika kadar sürer.</li></ol>',
         '<h2>Dosyalar: iki yol var, kolay olanı seçin</h2><ul><li><b>Her metin bir dosya.</b> Dosyanın adı metnin numarasıdır: <code>12.m4a</code></li><li><b>Uzun bir kayıt.</b> Metinleri sayfadaki sırayla okuyun, her metinden sonra iki saniye susun. Dosyanın adı ilk ve son numaradır: <code>1-10.m4a</code></li></ul><p>Telefonun verdiği dosyayı değiştirmeden gönderin (m4a, mp3, wav olur). Bütün dosyalar tek klasörde dursun.</p>',
         '<h2>Sonra ne olur</h2><p>Kayıtlar kesilir ve sesleri dengelenir. İkinci bir kişi hepsini metne bakarak dinler. Yalnız onun «doğru» dediği kayıtlar uygulamaya girer. «Bir daha» dediği olursa numarasını size söyleriz.</p></section>',
         '<section class="page"><h1>Yayın izni</h1><p class="draft">Taslak. İmzadan önce iki taraf okusun; istenen yer değiştirilir.</p><ol>' + "".join(f"<li>{E(x)}</li>" for x in LEAVE) + "</ol>",
         '<div class="form"><p><span class="box"></span>Adım uygulamada yazılsın.</p><p><span class="box"></span>Adım yazılmasın.</p>' + "".join(f'<div class="line"><span>{x}</span><i></i></div>' for x in ("Okuyanın adı", "Tarih", "İmza", "Kayıtları alan", "İmza")) + "</div></section>"]
    for title, rows in W:
        ns = [num[key(t)] for t, _ in rows]; run = f"{ns[0]}-{ns[-1]}" if len(ns) > 1 else ""
        o.append(f'<section{" class=part" if title.startswith("Kelile") else ""}><h3><span>{E(title)}</span>{f"<small>tek kayıt: {run}.m4a</small>" if run else ""}</h3>' + "".join(f'<div class="row"><b>{n}</b><p lang="ar">{E(t)}</p></div>' for n, (t, _) in zip(ns, rows)) + "</section>")
    return "\n".join(o) + "\n</html>\n"


def cmd_sheet(path):
    d = cmd_list(); p = pathlib.Path(path) if path else SHEET; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(sheet_html(d), encoding="utf-8"); print("written:", p); return 0


# ---------- the sound ----------
def clipped(s):
    """how often the voice stands flat at the top of the scale (three samples or more)"""
    n = run = 0
    for x in s:
        if x > 32100 or x < -32100: run += 1
        else:
            n += run >= 3; run = 0
    return n + (run >= 3)


def level(s):
    """dB of the voice itself (the frames within 20 dB of its loud ones), and the highest peak"""
    db = NI.envelope(s) or [-90.0]; top = sorted(db)[int(len(db) * .95)]; v = [10 ** (x / 10) for x in db if x > top - 20]
    return 10 * math.log10(sum(v) / len(v)), 20 * math.log10(max(max(s), -min(s), 1) / 32768)


def even(s):
    lv, pk = level(s); g = min(TARGET - lv, PEAK - pk); f = 10 ** (g / 20)
    return array.array("h", (max(-32767, min(32767, round(x * f))) for x in s)), round(lv + g, 1), round(lv, 1)


def trim(s, a, b, pad=120):
    lo, hi = max(0, a - pad) * RATE // 1000, min(len(s), (b + pad) * RATE // 1000); c = array.array("h", s[lo:hi]); n = min(len(c) // 2, RATE * 10 // 1000)
    for i in range(n): c[i] = int(c[i] * i / n); c[-1 - i] = int(c[-1 - i] * i / n)   # 10 ms in, 10 ms out: no click at a cut
    return c


def weight(t):
    return max(1, len(re.sub("[^\u0621-\u064A]", "", t)) + 4 * len(re.findall("[،؛:]", t)))


def pace(rows):
    """how long this speaker needs for a text: a fixed part and so much a letter, learned from the recordings themselves (a middle value, from eight on)"""
    k = sorted((r["ms"] - 300) / weight(r["t"]) for r in rows); return max(30.0, k[len(k) // 2]) if len(k) >= 8 else 95.0


def cmd_import(folder, work, min_gap):
    folder, work = pathlib.Path(folder), pathlib.Path(work)
    if not folder.is_dir(): sys.exit(f"{folder} is not a folder")
    if not shutil.which("ffmpeg"): sys.exit("ffmpeg is needed")
    d = load(); N = by_no(d); order = today(d); (work / "clips").mkdir(parents=True, exist_ok=True)
    rec = work / "import.json"; R = {int(k): v for k, v in json.loads(rec.read_text(encoding="utf-8"))["clips"].items()} if rec.is_file() else {}
    raw, bad = {}, []
    for p in sorted(folder.rglob("*")):
        if not p.is_file() or p.name.startswith(".") or p.name in ("Thumbs.db", "desktop.ini"): continue
        if p.suffix.lower() not in NI.EXTS: bad.append(f"{p.name}: ses dosyası olarak tanınmadı ({', '.join(x[1:] for x in NI.EXTS)} olur)"); continue
        m = FILE.match(p.stem.strip())
        if not m: bad.append(f"{p.name}: ad numara değil (12.m4a ya da 12-21.m4a)"); continue
        a, b = int(m.group(1)), int(m.group(2) or m.group(1))
        if a not in N or b not in N: bad.append(f"{p.name}: listede böyle bir numara yok"); continue
        if a not in order or b not in order: bad.append(f"{p.name}: bu metin bugünkü sayfada yok; yeni sayfadan okunmalı"); continue
        if order.index(b) < order.index(a): bad.append(f"{p.name}: sayfada {b} numara {a} numaradan önce geliyor"); continue
        ns = order[order.index(a): order.index(b) + 1]
        try: s = NI.decode(p)
        except ValueError: bad.append(f"{p.name}: dosya açılamadı (bozuk ya da yarım gelmiş); yeniden gönderilmeli"); continue
        if len(s) < RATE // 5: bad.append(f"{p.name}: içinde ses yok"); continue
        lo, hi, gaps, info = NI.pauses(NI.envelope(s), min_gap)
        if "error" in info: bad.append(f"{p.name}: ses odanın gürültüsünden ayrılmıyor; daha yakından ve sessiz odada kaydedin"); continue
        if len(ns) == 1: segs, fl = [(lo, hi)], [[]]
        else:
            r = NI.align([weight(N[n]["t"]) for n in ns], lo, hi, gaps, min_gap)
            if r["status"] == "refused": bad.append(f"{p.name}: {len(ns)} metin için {len(ns) - 1} ara gerekir, {len(gaps)} ara bulundu; hiçbir yer kesilmedi"); continue
            segs, fl = [(x["a"], x["b"]) for x in r["rows"]], [["kesim yeri belli değil"] if any("ambiguous" in f or "longer pause" in f for f in x["flags"]) else [] for x in r["rows"]]
        for n, (x, y), f in zip(ns, segs, fl):
            if n in raw: bad.append(f"{p.name}: {n} numara iki dosyada var ({raw[n][1]}); ikisi de alınmadı" if raw[n][0] else f"{p.name}: {n} numara yine var"); raw[n] = (None, p.name, []); continue
            raw[n] = (trim(s, x, y), p.name, f)
    for n, (c, src, f) in raw.items():
        if c is None: R.pop(n, None); continue
        hot = clipped(c); lv0, pk0 = level(c); out, lv, was = even(c); f = list(f)
        if hot >= 5: f.append("ses çatlamış (telefon çok yakın)")
        elif pk0 > -3 and pk0 - lv0 < 13: f.append("ses çatlamış olabilir (telefon çok yakın)")   # a phone's m4a rounds the flat tops off again: then only the peak, 17 dB over a clean voice, 12 and less over a clipped one, tells
        if was < -42: f.append("çok kısık kaydedilmiş")
        dst = work / "clips" / f"{n:03d}.m4a"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(RATE), "-ac", "1", "-i", "-", "-c:a", "aac", "-b:a", "56k", "-map_metadata", "-1", "-fflags", "+bitexact", "-flags:a", "+bitexact", "-movflags", "+faststart", str(dst)], input=out.tobytes(), check=True)
        R[n] = {"k": N[n]["k"], "t": N[n]["t"], "file": dst.name, "from": src, "ms": len(c) * 1000 // RATE, "db": lv, "was": was, "sha": hashlib.sha256(dst.read_bytes()).hexdigest()[:16], "own": f}
    R = {n: r for n, r in R.items() if n in order and N[n]["k"] == r["k"]}; k = pace(list(R.values()))
    for r in R.values():
        q = r["ms"] / (300 + weight(r["t"]) * k); r["ratio"] = round(q, 2); r["flags"] = r["own"] + (["çok kısa: metin yarım kalmış olabilir"] if q < .55 else ["çok uzun: arada başka ses olabilir"] if q > 1.8 else [])
    miss = [n for n in order if n not in R]
    rec.write_text(json.dumps({"date": date.today().isoformat(), "clips": {str(n): R[n] for n in sorted(R)}, "missing": miss, "refused": bad}, ensure_ascii=False, indent=1), encoding="utf-8")
    (work / "dinle.html").write_text(listen_html(R, N, miss, bad), encoding="utf-8")
    print(f"{len(R)} clips, {sum(bool(r['flags']) for r in R.values())} with a remark, {len(miss)} of {len(order)} missing, {len(bad)} refused → {work / 'dinle.html'}")
    for b in bad: print("  !", b)
    return 0


def runs(ns):
    """[1, 2, 3, 7] → «1–3, 7»"""
    o = []
    for n in ns:
        if o and n == o[-1][1] + 1: o[-1][1] = n
        else: o.append([n, n])
    return ", ".join(str(a) if a == b else f"{a}–{b}" for a, b in o)


def listen_html(R, N, miss, bad):
    """the second person's page: hear, look at the text, say «doğru» or «bir daha»; the answers leave as karar.json"""
    E = html.escape; rows = "".join(f'<li id="r{n}" data-n="{n}" data-sha="{r["sha"]}"><div class="t"><b>{n}</b><p lang="ar" dir="rtl">{E(r["t"])}</p></div>{"".join(f"<p class=w>{E(x)}</p>" for x in r["flags"])}<div class="b"><button class="p" type="button">Dinle</button><button class="y" type="button" aria-pressed="false" disabled>Doğru</button><button class="n" type="button" aria-pressed="false" disabled>Bir daha</button></div><audio preload="none" src="clips/{r["file"]}"></audio></li>' for n, r in sorted(R.items()))
    note = (f'<p class="w">Eksik numaralar: {runs(miss)}</p>' if miss else "") + "".join(f'<p class="w">{E(b)}</p>' for b in bad)
    return f"""<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Qissa · dinleme sayfası</title><style>{face()}
body{{font:16px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif;color:#1c1a16;background:#faf8f3;margin:0 auto;max-width:720px;padding:16px 16px 120px}}h1{{font-size:26px;margin:8px 0}}ul{{list-style:none;margin:0;padding:0}}
li{{background:#fff;border:1px solid #d9d4c7;border-radius:12px;padding:12px 14px;margin:12px 0}}li.ok{{border-color:#1d6b45}}li.no{{border-color:#a13a1f}}.t{{display:grid;grid-template-columns:40px 1fr;gap:10px;align-items:baseline}}.t p{{margin:0;font:26px/1.95 "Qissa Naskh","Noto Naskh Arabic","Amiri",serif;text-align:right}}
.w{{color:#8c3212;margin:4px 0;font-size:14px}}.b{{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}}button{{font:inherit;min-height:46px;padding:0 18px;border-radius:10px;border:1px solid #8b8577;background:#fff;color:inherit}}button:disabled{{opacity:.45}}.p,#save{{background:#1c1a16;color:#fff;border-color:#1c1a16}}
[aria-pressed=true].y{{background:#1d6b45;color:#fff}}[aria-pressed=true].n{{background:#a13a1f;color:#fff}}button:focus-visible,input:focus-visible{{outline:3px solid #2b5fa8;outline-offset:2px}}footer{{position:fixed;inset:auto 0 0;background:#fff;border-top:1px solid #d9d4c7;padding:10px 16px;display:flex;gap:10px;align-items:center;justify-content:center;flex-wrap:wrap}}input{{font:inherit;min-height:44px;padding:0 10px;border:1px solid #8b8577;border-radius:8px;width:190px}}</style>
<h1>Dinleme sayfası</h1><p>Her kaydı metne bakarak dinleyin. Bir hareke bile farklıysa «Bir daha» deyin. Yalnız «Doğru» dedikleriniz uygulamaya girer. Okuyan kişi kendi kaydını onaylamaz.</p>{note}<ul>{rows}</ul>
<footer><label>Dinleyen <input id="who" autocomplete="name"></label><span id="c" role="status"></span><button id="save" type="button">Kararı kaydet</button></footer>
<script>const K="qissa-dinle493",$=s=>[...document.querySelectorAll(s)];let S={{who:"",v:{{}}}};try{{S=Object.assign(S,JSON.parse(localStorage.getItem(K)||"{{}}"))}}catch(e){{}}
const keep=()=>{{try{{localStorage.setItem(K,JSON.stringify(S))}}catch(e){{}}}},who=document.getElementById("who");who.value=S.who;who.oninput=()=>{{S.who=who.value.trim();keep()}};
const L=$("li"),draw=()=>{{let y=0,n=0;L.forEach(l=>{{const r=S.v[l.dataset.n],on=r&&r.sha===l.dataset.sha?r.ok:null;l.className=on===true?"ok":on===false?"no":"";l.querySelector(".y").setAttribute("aria-pressed",on===true);l.querySelector(".n").setAttribute("aria-pressed",on===false);if(on!==null)l.querySelectorAll("button").forEach(b=>b.disabled=false);y+=on===true;n+=on===false}});document.getElementById("c").textContent=y+" doğru, "+n+" bir daha, "+(L.length-y-n)+" dinlenmedi"}};
L.forEach(l=>{{const a=l.querySelector("audio");l.querySelector(".p").onclick=()=>{{$("audio").forEach(x=>x!==a&&x.pause());a.currentTime=0;a.play().catch(()=>0)}};a.onerror=()=>{{if(l.querySelector(".x"))return;const p=document.createElement("p");p.className="w x";p.setAttribute("role","alert");p.textContent="Ses açılmadı. «clips» klasörü bu sayfayla aynı yerde durmalı.";l.append(p)}};a.onended=()=>l.querySelectorAll("button").forEach(b=>b.disabled=false);for(const[c,ok]of[["y",true],["n",false]])l.querySelector("."+c).onclick=()=>{{S.v[l.dataset.n]={{ok,sha:l.dataset.sha}};keep();draw()}}}});
document.getElementById("save").onclick=()=>{{if(!S.who){{who.focus();return}}const v={{}};L.forEach(l=>{{const r=S.v[l.dataset.n];if(r&&r.sha===l.dataset.sha)v[l.dataset.n]=r}});const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([JSON.stringify({{listener:S.who,date:new Date().toISOString().slice(0,10),v}},null,1)],{{type:"application/json"}}));a.download="karar.json";a.click()}};draw()</script></html>
"""


# ---------- into the app, and out of it ----------
def cmd_pack(work, verdict, speaker, signed, show):
    if not speaker or not re.fullmatch(r"\d{4}-\d\d-\d\d", signed or ""): sys.exit("no leave, no pack: --speaker \"NAME\" --signed YYYY-MM-DD (the date on the signed page)")
    try: day = date.fromisoformat(signed)
    except ValueError: sys.exit(f"{signed} is not a day")
    if day > date.today() + timedelta(days=1): sys.exit(f"{signed} has not come yet: the date on the signed page is needed")
    work = pathlib.Path(work); R = json.loads((work / "import.json").read_text(encoding="utf-8"))["clips"]; V = json.loads(pathlib.Path(verdict).read_text(encoding="utf-8")); who = (V.get("listener") or "").strip()
    if not who: sys.exit("the verdict names no listener")
    if same_man(who, speaker): sys.exit("the speaker does not pass his own recording: a second person listens")
    d = cmd_list(); N = by_no(d); now = {key(t) for _, r in wanted() for t, _ in r}; put, left = 0, []
    if d["speaker"] and d["speaker"]["name"] != speaker and d["passed"]: sys.exit(f"the recordings in the app are {d['speaker']['name']}'s: one voice only (--withdraw all first)")
    CLIPS.mkdir(parents=True, exist_ok=True)
    for n, v in sorted(V.get("v", {}).items(), key=lambda x: int(x[0])):
        r = R.get(n); f = work / "clips" / (r or {}).get("file", "-")
        if not v.get("ok"):
            p = d["passed"].get((r or {}).get("k")); same = p and p["file"].endswith(f"-{(v.get('sha') or '?')[:10]}.m4a")   # the very clip that is in the app was heard again and sent back: it leaves
            if same: (CLIPS / p["file"]).unlink(missing_ok=True); del d["passed"][r["k"]]
            left.append(f"{n}: bir daha" + (" (taken out of the app)" if same else "")); continue
        if not r or not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest()[:16] != v.get("sha"): left.append(f"{n}: another file than the one that was heard"); continue
        if int(n) not in N or N[int(n)]["k"] != r["k"] or r["k"] not in now: left.append(f"{n}: the text has changed since"); continue
        old = d["passed"].get(r["k"]); name = f"{int(n):03d}-{hashlib.sha256(f.read_bytes()).hexdigest()[:10]}.m4a"
        if old and old["file"] != name: (CLIPS / old["file"]).unlink(missing_ok=True)
        shutil.copyfile(f, CLIPS / name); d["passed"][r["k"]] = {"n": int(n), "file": name, "ms": r["ms"], "by": who, "on": V.get("date") or date.today().isoformat()}; put += 1
    d["speaker"] = {"name": speaker, "signed": signed, "show": bool(show)} if d["passed"] else None; save(d)   # no recording, no name
    if CLIPS.is_dir() and not any(CLIPS.iterdir()): CLIPS.rmdir()
    print(f"{put} packed, {len(left)} left out; {len(d['passed'])} of {len(d['items'])} texts have a voice now. Rebuild the page: python3 tools/build_prototype.py"); [print("  -", x) for x in left]; return 0


def cmd_withdraw(what):
    d = load(); ns = None if what == "all" else {int(x) for x in what.split(",")}; out = [k for k, v in d["passed"].items() if ns is None or v["n"] in ns]
    for k in out: (CLIPS / d["passed"].pop(k)["file"]).unlink(missing_ok=True)
    if not d["passed"]:
        d["speaker"] = None
        if CLIPS.is_dir() and not any(CLIPS.iterdir()): CLIPS.rmdir()
    save(d); print(f"{len(out)} withdrawn, {len(d['passed'])} left. Rebuild the page."); return 0


def for_page():
    """what the page is told (tools/build_prototype.py): null as long as nothing has passed. {by, c: {key: [file, ms]}}; a clip whose text stands nowhere any more, or whose file is gone, is not told"""
    d = load() if LIST.is_file() else None
    if not d or not d["passed"] or not (d.get("speaker") or {}).get("signed"): return None
    now = {key(t) for _, r in wanted() for t, _ in r}; c = {k: [v["file"], v["ms"]] for k, v in sorted(d["passed"].items()) if k in now and v.get("by") and (CLIPS / v["file"]).is_file()}
    return {"by": d["speaker"]["name"] if d["speaker"].get("show") else "", "c": c} if c else None


def cmd_check():
    d = load(); bad = []; ns = [i["n"] for i in d["items"]]; ks = {i["k"] for i in d["items"]}; W = [t for _, r in wanted() for t, _ in r]
    if len(set(ns)) != len(ns) or len(ks) != len(ns): bad.append("a number or a key stands twice")
    bad += [f"{i['n']}: the key is not its text's" for i in d["items"] if key(i["t"]) != i["k"]] + [f"not on the list (run --sheet): {t}" for t in W if key(t) not in ks]
    if not SHEET.is_file() or SHEET.read_text(encoding="utf-8") != sheet_html(d) if not bad else False: bad.append("docs/ses-kayit-sayfasi.html is not today's sheet: run --sheet")
    for k, v in d["passed"].items():
        if k not in ks or not v.get("by") or not (CLIPS / v["file"]).is_file(): bad.append(f"{v.get('n')}: passed without a listener, a text or a file")
    if d["passed"] and not (d.get("speaker") or {}).get("signed"): bad.append("recordings without the speaker's signed leave")
    files = {p.name for p in CLIPS.iterdir()} if CLIPS.is_dir() else set(); bad += [f"a file nobody passed: {x}" for x in sorted(files - {v["file"] for v in d["passed"].values()})]
    print(f"voice493: {len(W)} texts to read, {len(d['passed'])} passed · {'; '.join(bad) if bad else 'ok'}"); return 1 if bad else 0


# ---------- made-up sound, for the self-test and for trying the page ----------
def tone(t, f=190.0, loud=.25, slow=1.0, hot=False, rnd=random.Random(493)):
    """a hum as long as the text would take, with a little life in it: NOT a voice, only something to cut"""
    n = int(RATE * (.3 + weight(t) * .08 * slow)); s = array.array("h")
    for i in range(n):
        x = loud * (.75 + .25 * math.sin(i / RATE * 2 * math.pi * 3)) * (math.sin(i * f / RATE * 6.2832) + .4 * math.sin(i * f * 2 / RATE * 6.2832)) * min(1, i / 480, (n - i) / 480); s.append(int(max(-1, min(1, x * (9 if hot else 1))) * 32767))
    return s


def hush(ms, rnd=random.Random(7)):
    return array.array("h", (rnd.randint(-25, 25) for _ in range(RATE * ms // 1000)))


def wav(p, s):
    pathlib.Path(p).write_bytes(NI.wav_bytes(s))


def made(folder, d, singles, ranges, **odd):
    """write made-up recordings: singles as N.wav, ranges as A-B.wav; odd: {n: kwargs of tone}"""
    N = by_no(d); folder = pathlib.Path(folder); folder.mkdir(parents=True, exist_ok=True)
    say = lambda n: tone(N[n]["t"], 150 + n % 90, **odd.get(f"n{n}", {}))
    for n in singles: wav(folder / f"{n}.wav", hush(700) + say(n) + hush(900))
    for a, b in ranges:
        s = hush(800)
        for n in range(a, b + 1): s += say(n) + hush(1600)
        wav(folder / f"{a}-{b}.wav", s)


def cmd_selftest():
    global ROOT, LIST, SHEET, CLIPS
    here = ROOT; ok = []; T = lambda name, c: ok.append((name, bool(c)))
    with tempfile.TemporaryDirectory(prefix="voice493-") as td:
        t = pathlib.Path(td); ROOT = t / "app"
        for x in ("content/samples", "content/rules"): (ROOT / x).parent.mkdir(parents=True, exist_ok=True); (ROOT / x).symlink_to(here / x)
        for x in ("lessons491.json", "first_steps.json"): shutil.copy(here / "content" / x, ROOT / "content" / x)
        LIST, SHEET, CLIPS = ROOT / "content/voice493.json", ROOT / "docs/ses-kayit-sayfasi.html", ROOT / "prototype/narration/hoca"
        cmd_sheet(None); d = load(); n0 = {i["k"]: i["n"] for i in d["items"]}; T("the serial's 98 sentences come first", [i["at"].split("/")[0] for i in d["items"][:98]] == sorted(i["at"].split("/")[0] for i in d["items"][:98]) and d["items"][97]["at"].startswith("kalila-10") and not d["items"][98]["at"].startswith("kalila"))
        T("nothing passed: the page is told nothing", for_page() is None and cmd_check() == 0)
        made(t / "in", d, [11, 12, 13, 14, 15, 16], [(1, 10)], n12=dict(hot=True), n13=dict(slow=3.2), n14=dict(slow=.2), n15=dict(loud=.02)); (t / "in/b").mkdir(); shutil.copy(t / "in/16.wav", t / "in/b/16.wav"); wav(t / "in/deneme.wav", hush(300)); wav(t / "in/20-24.wav", hush(500) + tone("نَصَرَ يَنْصُرُ") + hush(500))
        cmd_import(t / "in", t / "w", 500); I = json.loads((t / "w/import.json").read_text(encoding="utf-8")); C = I["clips"]; fl = lambda n: " ".join(C[str(n)]["flags"])
        T("one long take gives its ten clips", all(str(n) in C for n in range(1, 11)) and all(.7 < C[str(n)]["ratio"] < 1.4 for n in range(1, 11)))
        T("clipped, too long and too short are said", "çatlamış" in fl(12) and "uzun" in fl(13) and "kısa" in fl(14) and not C["11"]["flags"])
        T("loudness is even", all(abs(r["db"] - TARGET) < 1.5 for n, r in C.items() if n != "12") and C["15"]["was"] < -30)
        T("missing numbers and refused files are said", 16 in I["missing"] and any("iki dosyada" in b for b in I["refused"]) and 17 in I["missing"] and 20 in I["missing"] and any("deneme" in b for b in I["refused"]) and any("20-24" in b and "kesilmedi" in b for b in I["refused"]))
        V = {"listener": "İkinci Kişi", "date": "2026-01-02", "v": {n: {"ok": n not in ("12", "13"), "sha": C[n]["sha"]} for n in C if n != "9"}}; V["v"]["8"]["sha"] = "0" * 16; f = t / "karar.json"; f.write_text(json.dumps(V), encoding="utf-8")
        def dies(*a):
            try: cmd_pack(t / "w", f, *a); return False
            except SystemExit: return True
        T("no leave, no pack; his own ear is not enough", dies("Okuyan", None, False) and dies("ikinci kişi", "2026-01-01", False) and for_page() is None)
        cmd_pack(t / "w", f, "Okuyan", "2026-01-01", False); P = for_page(); got = {v["n"] for v in load()["passed"].values()}
        T("a day that is none, or has not come, is no leave", dies("Okuyan", "2026-13-45", False) and dies("Okuyan", "2999-01-01", False))
        T("only what was passed is packed", got == {int(n) for n in C} - {8, 9, 12, 13} and len(P["c"]) == len(got) and P["by"] == "" and cmd_check() == 0)
        f.write_text(json.dumps({"listener": "İkinci Kişi", "v": {"7": {"ok": False, "sha": C["7"]["sha"]}}}), encoding="utf-8"); cmd_pack(t / "w", f, "Okuyan", "2026-01-01", False); got.discard(7)
        T("a clip of the app that is sent back leaves the app", 7 not in {v["n"] for v in load()["passed"].values()} and len(for_page()["c"]) == len(got) and cmd_check() == 0)
        L = json.loads((ROOT / "content/first_steps.json").read_text(encoding="utf-8")); w = "asad"; was = norm(L["words"][w]["ar"])
        for z in [*L["words"].values(), *L["forms"].values()]:
            if norm(z["ar"]) == was: z["ar"] = "ثَعْلَبٌ"
        (ROOT / "content/first_steps.json").write_text(json.dumps(L, ensure_ascii=False), encoding="utf-8")
        T("a new text gets a new number, no old number moves", cmd_check() == 1 and cmd_sheet(None) == 0 and all({i["k"]: i["n"] for i in load()["items"]}[k] == n for k, n in n0.items()) and cmd_check() == 0)
        d = load(); o = today(d); new = max(i["n"] for i in d["items"]); i = o.index(new); a, b, gone = o[i - 1], o[i + 1], next(iter(set(by_no(d)) - set(o))); N = by_no(d); q = hush(800)
        for n in (a, new, b): q += tone(N[n]["t"], 150 + n % 90) + hush(1600)
        (t / "in2").mkdir(); wav(t / f"in2/{a}-{b}.wav", q); wav(t / f"in2/{gone}.wav", hush(400) + tone("بَابٌ") + hush(400)); wav(t / "in2/50.wav", array.array("h")); wav(t / "in2/51.wav", array.array("h", bytes(RATE * 4))); (t / "in2/52.caf").write_bytes(b"caff"); (t / "in2/54.m4a").write_bytes(b"\0\0\0\x20ftypM4A ")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(RATE), "-ac", "1", "-i", "-", "-ar", "44100", "-ac", "2", "-c:a", "aac", "-b:a", "64k", str(t / "in2/53.m4a")], input=(hush(500) + tone(N[53]["t"], hot=True) + hush(500)).tobytes(), check=True); cmd_import(t / "in2", t / "w2", 500); J = json.loads((t / "w2/import.json").read_text(encoding="utf-8")); no = " ".join(J["refused"])
        T("a long take follows today's sheet, where a new text stands in the middle with a high number", sorted(map(int, J["clips"])) == sorted((a, new, b, 53)) and J["clips"][str(new)]["t"] == N[new]["t"] and gone not in J["missing"] and f"{gone}.wav: bu metin" in no)
        T("an empty file, silence, a broken one and another kind of file are said", all(x in no for x in ("50.wav: içinde ses yok", "51.wav", "52.caf", "54.m4a: dosya açılamadı")))
        T("a clipped recording is known through a phone's m4a too, a clean one is not blamed", "çatlamış" in " ".join(J["clips"]["53"]["flags"]) and not J["clips"][str(new)]["flags"])
        S0 = (ROOT / "content/first_steps.json").read_text(encoding="utf-8"); bad = 0
        for v in ("لَا إِلَهَ إِلَّا اللَّهُ", "قَالَ اللَّهُ: اقْرَأْ", "﴿اقْرَأْ﴾"):
            L = json.loads(S0); L["words"][w]["ar"] = v; (ROOT / "content/first_steps.json").write_text(json.dumps(L, ensure_ascii=False), encoding="utf-8")
            try: cmd_list()
            except SystemExit as e: bad += "a verse is not read here" in str(e)
        (ROOT / "content/first_steps.json").write_text(S0, encoding="utf-8"); T("a verse in a lesson or a first step is refused too", bad == 3 and cmd_check() == 0)
        (CLIPS / "x.m4a").write_bytes(b"x"); T("a file nobody passed is seen", cmd_check() == 1); (CLIPS / "x.m4a").unlink()
        cmd_withdraw("1,2"); T("two withdrawn", len(for_page()["c"]) == len(got) - 2); cmd_withdraw("all"); T("and back to nothing", for_page() is None and not CLIPS.exists() and cmd_check() == 0)
    print(); [print("ok  " if c else "FAIL", n) for n, c in ok]; return 0 if all(c for _, c in ok) else 1


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); g = a.add_mutually_exclusive_group(required=True)
    g.add_argument("--list", action="store_true"); g.add_argument("--sheet", nargs="?", const=""); g.add_argument("--import", dest="imp"); g.add_argument("--pack"); g.add_argument("--withdraw"); g.add_argument("--check", action="store_true"); g.add_argument("--selftest", action="store_true")
    a.add_argument("--out"); a.add_argument("--min-gap", type=int, default=700); a.add_argument("--verdict"); a.add_argument("--speaker"); a.add_argument("--signed"); a.add_argument("--show-name", action="store_true"); o = a.parse_args()
    if o.list: cmd_list(); return 0
    if o.sheet is not None: return cmd_sheet(o.sheet)
    if o.imp: return cmd_import(o.imp, o.out or sys.exit("--out WORK is needed"), o.min_gap)
    if o.pack: return cmd_pack(o.pack, o.verdict or sys.exit("--verdict karar.json is needed"), o.speaker, o.signed, o.show_name)
    if o.withdraw: return cmd_withdraw(o.withdraw)
    return cmd_check() if o.check else cmd_selftest()


if __name__ == "__main__":
    sys.exit(main())
