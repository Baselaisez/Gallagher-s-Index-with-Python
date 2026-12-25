#!/usr/bin/env python3
"""voice_tinyvoca.py — (v368-V) the app's own reading spoken by an OPEN neural voice, at build time. OFF by default.

    python3 tools/voice_tinyvoca.py --selftest            # no model, no network: the reading → the model's 49 symbols, nothing lost
    python3 tools/voice_tinyvoca.py --fetch               # download the pinned model (21 MB) + its symbol table + LICENSE, sha256 checked
    python3 tools/voice_tinyvoca.py --say "نَصٌّ" out.wav    # one sentence (needs the fetched model, numpy, onnxruntime)
    python3 tools/voice_app.py --engine tinyvoca          # the shelf's delivery path (v349) with this voice

The voice: «tiny-voca-arabic v2.1» (huggingface.co/oddadmix/tiny-voca-arabic-v2.1, pinned revision below): a 4.5 M-parameter
Modern Standard Arabic model trained from scratch on a published synthetic corpus; model card and dataset card both say
«License: Apache-2.0». It takes PHONEMES, so — as with eSpeak (v349) and Azure (v355) — what it says is the app's own
reading (tools/voice_eval.g2p: every written vowel and case ending, the article assimilated, waṣl elided), not its own
guess: this file maps that reading onto the model's symbols and adds only what the model's own front end adds by rule
(a / aː backed beside ص ض ط ظ ق and after خ غ ر; the dark lām of الله; the stressed vowel). Nothing of the downloaded
repository is executed: its ONNX graph is run by onnxruntime and its symbol table is compared with the one pinned here.

What is NOT established (CLAUDE.md «v368-V»): the card calls its eight voices «synthetic» without naming what generated
them; no human has judged the sound; the 30-sentence measure is a recogniser's (Whisper-small), not an ear's. So the
deploy switch `app_voice` stays 'false' and `voice_engine` stays 'espeak' until the owner has heard the sample.
"""
import argparse, hashlib, io, json, os, pathlib, re, sys, urllib.request, wave

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import voice_eval as ve                  # noqa: E402  (the reading)

REPO = "oddadmix/tiny-voca-arabic-v2.1"
REVISION = "8562a4eabc31f6d01f3c65ac96df4ad9f6af254b"
FILES = {"onnx/model.onnx": "5e4d26c9188345142080dd84f1382678e8ec066798bdf36607a42ad23ab2d1ca",
         "onnx/model.json": "e622c35c3a872633b6655da174fd20fc26572816f321678c3c379d9f8031a984",
         "LICENSE": "cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30"}
VOICE_ID = "tinyvoca368"
VOICES = ["a000", "am6", "nf2", "nm2", "sf1", "sm3", "pf4", "pm2"]          # the card's order; sm3 = «story, male»
SYMBOLS = ["<pad>", "<bos>", "<eos>", "<sp>", "<unk>", ",", ".", "?", "!", ";", ":", "…", "b", "d", "dʒ", "dˤ", "f", "h", "j", "k", "l",
           "lˤ", "m", "n", "q", "r", "s", "sˤ", "t", "tˤ", "w", "x", "z", "ð", "ðˤ", "ħ", "ɣ", "ʃ", "ʔ", "ʕ", "θ", "a", "i", "u", "aː",
           "iː", "uː", "ɑ", "ɑː"]
ID = {s: i for i, s in enumerate(SYMBOLS)}
PUNCT = {"،": ",", ",": ",", ".": ".", "؟": "?", "!": "!", "؛": ";", ":": ":"}
EMPHATIC, BACK_AFTER = {"sˤ", "dˤ", "tˤ", "ðˤ", "q", "lˤ"}, {"x", "ɣ", "r"}
RATE, MAX_TOKENS, GAP_MS = 24000, 500, 150
_session = None


def model_dir():
    return pathlib.Path(os.environ.get("TINYVOCA_DIR") or pathlib.Path.home() / ".cache" / "qissa" / "tiny-voca-arabic-v2.1")


def voice_name():
    v = os.environ.get("TINYVOCA_VOICE", "sm3")
    if v not in VOICES:
        sys.exit(f"TINYVOCA_VOICE must be one of {VOICES}")
    return v


def tokens(text):
    """the app's reading of `text` → (token ids, stress flags) in the model's format: <bos>, phones, <sp> between words,
    the pause marks as their own tokens, <eos>; stress = 1 on the stressed vowel of each word."""
    marks = []
    words = ve.g2p(text, marks)
    after = dict(marks)
    written = [t for t in re.findall(r"[^\s،؛؟!.:,]+|[،؛؟!.:,]", text) if not re.fullmatch(r"[،؛؟!.:,]", t)]
    ids, st, prev_last = [ID["<bos>"]], [0], ""
    for wi, w in enumerate(words):
        w = list(w)
        if not w:
            continue
        syl, s = ve.syllables(w), ve.stress(w)
        k0 = sum(len(x) for x in syl[:s])
        vi = next((k for k in range(k0, k0 + len(syl[s])) if w[k] in ve.VOWELS), -1)
        bare = re.sub(r"[^ء-ي]", "", written[wi]) if wi < len(written) else ""
        ph = list(w)
        if "لله" in bare:                                  # the dark lām of الله, unless a kasra precedes it
            for k in range(len(w) - 2):
                if w[k] == "l" and w[k + 1] == "l" and w[k + 2] == "aː" and (w[k - 1] if k else prev_last) != "i":
                    ph[k + 1] = "lˤ"
        for k, p in enumerate(w):
            if p in ("a", "aː"):
                pr, nx = (ph[k - 1] if k else ""), (ph[k + 1] if k + 1 < len(w) else "")
                if pr in EMPHATIC or pr in BACK_AFTER or nx in EMPHATIC:
                    ph[k] = "ɑ" if p == "a" else "ɑː"
        if len(ids) > 1 and (wi - 1) not in after:
            ids.append(ID["<sp>"]); st.append(0)
        for k, p in enumerate(ph):
            ids.append(ID[p]); st.append(1 if k == vi else 0)
        if wi in after:
            ids.append(ID[PUNCT.get(after[wi], ",")]); st.append(0)
        prev_last = w[-1]
    ids.append(ID["<eos>"]); st.append(0)
    return ids, st


def pieces(text):
    """a sentence longer than the model's window is said clause by clause (split at its own pause marks)."""
    if len(tokens(text)[0]) <= MAX_TOKENS:
        return [text]
    out, cur = [], ""
    for part in re.findall(r"[^،؛؟!.:,]+[،؛؟!.:,]*", text):
        if cur and len(tokens(cur + part)[0]) > MAX_TOKENS:
            out.append(cur); cur = part
        else:
            cur += part
    return out + ([cur] if cur.strip() else [])


def have_model():
    d = model_dir()
    return all((d / f).is_file() for f in FILES)


def fetch():
    d = model_dir()
    for f, sha in FILES.items():
        p = d / f
        if p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest() == sha:
            print("have", f); continue
        p.parent.mkdir(parents=True, exist_ok=True)
        url = f"https://huggingface.co/{REPO}/resolve/{REVISION}/{f}"
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "voice-build"}), timeout=300) as r:
            data = r.read()
        got = hashlib.sha256(data).hexdigest()
        if got != sha:
            sys.exit(f"{f}: sha256 {got} is not the pinned {sha} — not written")
        p.write_bytes(data); print("fetched", f, len(data), "bytes")
    return 0


def session():
    global _session
    if _session is None:
        if not have_model():
            sys.exit("the voice model is not on this machine: python3 tools/voice_tinyvoca.py --fetch — nothing was downloaded")
        d = model_dir()
        if hashlib.sha256((d / "onnx/model.onnx").read_bytes()).hexdigest() != FILES["onnx/model.onnx"]:
            sys.exit("onnx/model.onnx is not the pinned file")
        meta = json.loads((d / "onnx/model.json").read_text(encoding="utf-8"))
        if meta.get("symbols") != SYMBOLS or meta.get("voices") != VOICES:
            sys.exit("the model's symbol or voice table is not the one this adapter was written for")
        import onnxruntime as ort
        so = ort.SessionOptions(); so.intra_op_num_threads = int(os.environ.get("TINYVOCA_THREADS", "2"))
        _session = ort.InferenceSession(str(d / "onnx/model.onnx"), so, providers=["CPUExecutionProvider"])
    return _session


def synthesize(text):
    """narration_generate's adapter contract: text → (WAV bytes, duration ms). 24 kHz mono, each sentence at one peak level."""
    sess, v = session(), VOICES.index(voice_name())     # stops here, before any import, when the model is not on this machine
    import numpy as np
    one = lambda x: np.array([x], dtype=np.float32)
    parts = []
    for piece in pieces(text):
        ids, st = tokens(piece)
        if len(ids) > 512:
            sys.exit(f"a clause of {len(ids)} phonemes is past the model's window: {piece[:60]}")
        a, _ = sess.run(None, {"tokens": np.array([ids], dtype=np.int64), "stress": np.array([st], dtype=np.int64), "voice": np.array([v], dtype=np.int64),
                               "speed": one(float(os.environ.get("TINYVOCA_SPEED", "1.0"))), "pitch_shift": one(0.0), "pitch_range": one(1.0)})
        if parts:
            parts.append(np.zeros(RATE * GAP_MS // 1000, dtype=np.float32))
        parts.append(a[0].astype(np.float32))
    x = np.concatenate(parts)
    x = x * (0.89 / (float(np.max(np.abs(x))) or 1.0))
    b = io.BytesIO()
    with wave.open(b, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE); w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
    return b.getvalue(), round(len(x) * 1000 / RATE)


def selftest():
    """no model, no network: over the 30-sentence test set the tokens ARE the app's reading (un-backing ɑ and the dark lām
    gives voice_eval.g2p back phoneme for phoneme), every phone is one of the 49 symbols, the four emphatics keep their own
    symbols, each word with a vowel carries exactly one stress, the pause marks are tokens — and nothing is synthesised."""
    rows, bad, emph, n_tok = ve.load_set(), [], set(), 0
    plain = {"ɑ": "a", "ɑː": "aː", "lˤ": "l"}
    for r in rows:
        ids, st = tokens(r["text"]); n_tok += len(ids)
        if ids[0] != ID["<bos>"] or ids[-1] != ID["<eos>"] or len(ids) != len(st) or any(not (0 <= i < len(SYMBOLS)) for i in ids):
            bad.append(r["id"] + ": frame"); continue
        words, cur, cur_s, stress = [], [], [], []
        for i, s in zip(ids[1:-1], st[1:-1]):
            sym = SYMBOLS[i]
            if sym == "<sp>" or sym in PUNCT.values():
                if cur:
                    words.append(cur); stress.append(sum(cur_s)); cur, cur_s = [], []
                continue
            cur.append(plain.get(sym, sym)); cur_s.append(s); emph.add(sym)
        if cur:
            words.append(cur); stress.append(sum(cur_s))
        want = [w for w in ve.g2p(r["text"]) if w]
        if words != want:
            bad.append(r["id"] + ": the tokens are not the reading")
        if any(n != 1 for n, w in zip(stress, words) if any(p in ve.VOWELS for p in w)):
            bad.append(r["id"] + ": stress")
        marks = sum(1 for c in r["text"] if c in PUNCT)
        if sum(1 for i in ids if SYMBOLS[i] in PUNCT.values()) > marks:
            bad.append(r["id"] + ": pause marks")
    refuses = False
    if not have_model():
        try:
            synthesize("نَصٌّ")
        except SystemExit as e:
            refuses = "nothing was downloaded" in str(e)
    out = {"sentences": len(rows), "tokens": n_tok, "bad": bad, "emphatics": sorted(emph & {"sˤ", "dˤ", "tˤ", "ðˤ"}), "backed": sorted(emph & {"ɑ", "ɑː"}),
           "symbols": len(SYMBOLS), "voice": voice_name(), "model_present": have_model(), "refuses_without_model": refuses or have_model(),
           "repo": REPO, "revision": REVISION}
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0 if not bad and len(out["emphatics"]) == 4 and out["refuses_without_model"] else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--selftest", action="store_true"); ap.add_argument("--fetch", action="store_true")
    ap.add_argument("--say", nargs=2, metavar=("TEXT", "OUT.wav")); ap.add_argument("--tokens", metavar="TEXT")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if a.fetch:
        return fetch()
    if a.tokens:
        ids, st = tokens(a.tokens)
        print(" ".join(("ˈ" if s else "") + SYMBOLS[i] for i, s in zip(ids, st))); return 0
    if a.say:
        data, ms = synthesize(a.say[0]); pathlib.Path(a.say[1]).write_bytes(data); print(ms, "ms"); return 0
    ap.print_help(); return 2


if __name__ == "__main__":
    sys.exit(main())
