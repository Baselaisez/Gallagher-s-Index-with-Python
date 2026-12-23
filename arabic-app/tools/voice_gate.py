#!/usr/bin/env python3
"""voice_gate.py NARRATION_DIR (v375-WEB) — may the app's own voice in this folder be published? tools/build_site.sh asks; exit 0 and the stories' ids
on stdout = keep it, anything else = the app's voice is taken out of the site (recordings by a teacher are never touched), and the line printed here says why.

Yes only when ALL of this holds:
  1. app-voice.json is there and names the voice the owner approved (23 Dec 2026): id tinyvoca368, voice sm3, and the very revision that
     research/voice-tinyvoca/RIGHTS.md records («Revision used»);
  2. every story on it has its index, of that voice; no story folder and no file lies there that the lists do not name;
  3. every clip is the file its name says (ch<N>-<first 10 hex of its sha256>.m4a), so nothing was exchanged or cut off on the way;
  4. tools/voice_app.py --verify passes for those stories: each chapter was spoken from TODAY'S text.
One fault takes the whole voice out: half a voice is not published. No clip is made, changed or fetched here."""
import hashlib, json, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
ID, VOICE = "tinyvoca368", "sm3"
RIGHTS = ROOT / "research/voice-tinyvoca/RIGHTS.md"
ENGINES = ("tinyvoca", "folder")          # how tools/voice_app.py marks its keys: spoken by the model here, or spoken elsewhere and listened to


def no(why):
    print("app voice: NOT published — " + why, file=sys.stderr); sys.exit(1)      # stderr: tools/web_release.py drops the build's stdout, a deploy log must hold this line


def read(p, what):
    try:
        j = json.loads(p.read_text(encoding="utf-8"))
    except FileNotFoundError:
        no(what + " is missing")
    except (OSError, ValueError) as e:
        no(f"{what} cannot be read ({type(e).__name__})")
    return j if isinstance(j, dict) else no(what + " is not a list of recordings")


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__.split("\n")[0])
    d = pathlib.Path(sys.argv[1])
    m = re.search(r"\|\s*Revision used\s*\|\s*`([0-9a-f]{40})`", RIGHTS.read_text(encoding="utf-8")) if RIGHTS.is_file() else None
    shelf = read(d / "app-voice.json", "the list app-voice.json")
    if not m:
        no("research/voice-tinyvoca/RIGHTS.md records no revision")
    for k, want in (("id", ID), ("voice", VOICE), ("revision", m[1])):
        if shelf.get(k) != want:
            no(f"the list names {k} «{shelf.get(k)}», approved is «{want}»")
    stories = shelf.get("stories")
    if not isinstance(stories, dict) or not stories or not all(re.fullmatch(r"[a-z0-9-]+", s) for s in stories):
        no("the list names no stories")
    extra = sorted({p.parent.name for p in d.glob("*/app")} - set(stories))
    if extra:
        no("not on the list: " + ", ".join(extra[:5]))
    marks, clips, size = set(), 0, 0
    for s in sorted(stories):
        a = d / s / "app"; ix = read(a / "index.json", f"the index of {s}")
        if ix.get("voice") != ID:
            no(f"{s} is spoken by «{ix.get('voice')}», not by {ID}")
        names = {"index.json"}
        for n, c in (ix.get("chapters") or {}).items():
            mark = re.fullmatch(r"[0-9a-f]{12}-(\w+)", str(c.get("key")))
            if not mark or mark[1] not in ENGINES:
                no(f"{s} ch{n} was not spoken by the approved voice (key «{c.get('key')}»)")
            marks.add(mark[1]); f = c.get("file")
            if not f:
                continue                      # a chapter with nothing to hear (verses, or clips that did not pass the listening test)
            b = (a / f).read_bytes() if re.fullmatch(r"ch\d+-[0-9a-f]{10}\.m4a", f) and (a / f).is_file() else no(f"{s}/{f} is missing or not named by its content")
            if hashlib.sha256(b).hexdigest()[:10] not in f:
                no(f"{s}/{f} is not the file its name says")
            names.add(f); clips += 1; size += len(b)
        left = sorted(p.name for p in a.iterdir() if p.name not in names)
        if left:
            no(f"{s} holds files its index does not name: " + ", ".join(left[:3]))
    if len(marks) != 1:
        no("the clips were made in different ways: " + ", ".join(sorted(marks)))
    r = subprocess.run([sys.executable, str(ROOT / "tools/voice_app.py"), "--verify", "--engine", marks.pop(), "--stories", ",".join(sorted(stories)), "--out", str(d)],
                       capture_output=True, text=True)
    if r.returncode:
        no("voice_app.py --verify: " + ((r.stdout or r.stderr).strip().splitlines() or ["failed"])[0 if r.stdout.strip() else -1])
    print(f"app voice: published — tiny-voca {VOICE}, revision {m[1][:12]}: {len(stories)} stories, {clips} chapter files, {size / 1e6:.1f} MB; every one from today's text", file=sys.stderr)
    print(",".join(sorted(stories)))


if __name__ == "__main__":
    main()
