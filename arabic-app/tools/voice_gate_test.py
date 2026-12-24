#!/usr/bin/env python3
"""voice_gate_test.py (v375-WEB) — tools/voice_gate.py lets the approved voice through and nothing else. In a folder of its own: the repository's tools,
two of its stories, and clips that are only bytes (the gate reads names, lists and texts; it never listens). Every fault is made alone, in a good
folder. Then build_site.sh's own lines are run on a good and on a bad folder (what stays, what goes, that the build goes on), and pubsplit.py is asked
for a page whose list of voiced stories is the gate's.   VOICE_GATE_ROOT=<arabic-app of another tree>: the voice tools and texts from there."""
import hashlib, json, os, pathlib, re, shutil, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parents[1]; SRC = pathlib.Path(os.environ.get("VOICE_GATE_ROOT") or HERE)
ONE, TWO = "al-asad-wa-al-far", "al-ghurab-wa-al-thalab"
fails = 0


def ok(what, good, more=""):
    global fails
    fails += not good; print(("PASS " if good else "FAIL ") + what + ("" if good else " — " + str(more)[:400]))


if not (SRC / "research/voice-tinyvoca/RIGHTS.md").is_file():
    sys.exit("voice_gate_test: NOT RUN — research/voice-tinyvoca/RIGHTS.md is not in this tree (VOICE_GATE_ROOT names another)")
with tempfile.TemporaryDirectory() as t:
    app = pathlib.Path(t) / "app"; (app / "tools").mkdir(parents=True)
    for f in [*SRC.glob("tools/*.py"), *SRC.glob("tools/*.json"), HERE / "tools/voice_gate.py"]: shutil.copy(f, app / "tools")
    for s in (ONE, TWO): shutil.copytree(SRC / "content/samples" / s, app / "content/samples" / s)
    shutil.copytree(SRC / "research/voice-tinyvoca", app / "research/voice-tinyvoca")
    RIGHTS = app / "research/voice-tinyvoca/RIGHTS.md"; rev = re.search(r"Revision used \| `([0-9a-f]{40})`", RIGHTS.read_text(encoding="utf-8"))[1]
    sys.dont_write_bytecode = True; sys.path.insert(0, str(app / "tools")); os.environ.pop("QISSA_VOICE_ENGINE", None); import voice_app as va

    def make(engine="tinyvoca"):
        d = app / "prototype/narration"; shutil.rmtree(d, ignore_errors=True); va.ENGINE = engine; shelf = {"id": "tinyvoca368", "voice": "sm3", "revision": rev, "stories": {}}
        for s in (ONE, TWO):
            a = d / s / "app"; a.mkdir(parents=True); ix = {"voice": "tinyvoca368", "chapters": {}}
            for (_, n), sens in va.chapter_jobs(app / "content/samples" / s).items():
                b = f"{s} {n}".encode() * 50; f = f"ch{n}-{hashlib.sha256(b).hexdigest()[:10]}.m4a"; (a / f).write_bytes(b)
                ix["chapters"][str(n)] = {"file": f, "bytes": len(b), "ms": 1, "key": va.key_of(sens), "sentences": {}}
            (a / "index.json").write_text(json.dumps(ix)); shelf["stories"][s] = 1
        (d / "app-voice.json").write_text(json.dumps(shelf)); (d / ONE / "audio").mkdir(); (d / ONE / "audio/ch1.m4a").write_bytes(b"a teacher"); return d

    def gate(d):
        r = subprocess.run([sys.executable, str(app / "tools/voice_gate.py"), str(d)], capture_output=True, text=True); return r.returncode, r.stderr.strip(), r.stdout.strip()

    def edit(p, fn):
        j = json.loads(p.read_text(encoding="utf-8")); fn(j); p.write_text(json.dumps(j), encoding="utf-8")

    c, m, o = gate(make()); ok("the approved voice, every clip from today's text: published, its stories named", c == 0 and "NOT" not in m and o == f"{ONE},{TWO}", m + o)
    c, m, o = gate(make("folder")); ok("the same voice spoken elsewhere and listened to: published", c == 0, m)
    first = lambda d: next((d / ONE / "app").glob("ch*.m4a")); CH = app / "content/samples" / ONE / "chapters/1.json"; TEXT = CH.read_text(encoding="utf-8")
    CH2 = app / "content/samples" / TWO / "chapters/1.json"; TEXT2 = CH2.read_text(encoding="utf-8")
    def newer(d, ch=CH, text=TEXT): j = json.loads(text); j["sentences"][0]["tokens"].pop(0); ch.write_text(json.dumps(j, ensure_ascii=False), encoding="utf-8")
    shelf = lambda fn: lambda d: edit(d / "app-voice.json", fn); index = lambda fn: lambda d: edit(d / TWO / "app/index.json", fn)
    FAULTS = [
        ("the list missing", lambda d: (d / "app-voice.json").unlink(), "list app-voice.json is missing"),
        ("the list broken off", lambda d: (d / "app-voice.json").write_text('{"id": "tiny'), "cannot be read"),
        ("another voice on the list", shelf(lambda j: j.update(id="app349")), "names id"),
        ("another speaker of the same model", shelf(lambda j: j.update(voice="am6")), "names voice"),
        ("another revision of the model", shelf(lambda j: j.update(revision="0" * 40)), "names revision"),
        ("a list that names no revision", shelf(lambda j: j.pop("revision")), "names revision"),
        ("an address in place of a story's name", shelf(lambda j: j["stories"].update({"../../x": 1})), "names no stories"),
        ("one story spoken by another voice", index(lambda j: j.update(voice="app349")), "is spoken by"),
        ("one chapter with another voice's key", index(lambda j: j["chapters"]["1"].update(key=j["chapters"]["1"]["key"][:12])), "not spoken by"),
        ("a chapter the index leaves out", index(lambda j: j["chapters"].pop("1")), "does not name"),
        ("another voice's clip under the approved one's name", lambda d: first(d).write_bytes(b"another voice"), "not the file its name says"),
        ("a clip missing", lambda d: first(d).unlink(), "is missing"),
        ("a clip its index does not name", lambda d: (d / ONE / "app/ch1.m4a").write_bytes(b"x"), "does not name"),
        ("a story that is not on the list", lambda d: shutil.copytree(d / TWO, d / "zz-other"), "not on the list"),
        ("a story on the list without its index", lambda d: (d / TWO / "app/index.json").unlink(), "is missing"),
    ]
    for what, fault, says in FAULTS:
        d = make(); fault(d); c, m, o = gate(d); ok("refused: " + what, c == 1 and "NOT published" in m and says in m and not o and len(m.splitlines()) == 1, (c, m, o)); CH.write_text(TEXT, encoding="utf-8")
    back = lambda: (CH.write_text(TEXT, encoding="utf-8"), CH2.write_text(TEXT2, encoding="utf-8"))
    d = make(); newer(d); c, m, o = gate(d); back(); ok("a clip of an older text (one story corrected after it was spoken): that story alone is left out and named, the other keeps its voice", c == 0 and o == TWO and "left out" in m and ONE in m, (c, m, o))
    d = make(); newer(d); newer(d, CH2, TEXT2); c, m, o = gate(d); back(); ok("refused: every story's clips of an older text", c == 1 and "no story's clips match" in m and not o, (c, m, o))
    d = make(); keep = RIGHTS.read_text(encoding="utf-8"); RIGHTS.unlink(); c, m, o = gate(d); RIGHTS.write_text(keep, encoding="utf-8"); ok("refused: no record of the rights beside the code", c == 1 and "records no revision" in m, m)

    # build_site.sh's own two lines, between them a copy of the narration as the script makes it
    ls = (HERE / "tools/build_site.sh").read_text(encoding="utf-8").splitlines(); ask = [x for x in ls if "tools/voice_gate.py prototype" in x]; drop = [x for x in ls if '-z "$VOICED"' in x]; cut = [x for x in ls if 'voice_gate.py --prune' in x]; ok("build_site.sh asks once, leaves out once, prunes once", len(ask) == len(drop) == len(cut) == 1, (ask, drop, cut))
    def site():
        out = pathlib.Path(t) / "site"; shutil.rmtree(out, ignore_errors=True); out.mkdir()
        r = subprocess.run(["bash", "-c", f'set -euo pipefail; cd "{app}"; OUT="{out}"; VOICE=""\n{ask[0]}\ncp -r prototype/narration "$OUT/narration"\n{drop[0]}\n{cut[0]}\necho "page: [$QISSA_VOICE377]"'], capture_output=True, text=True)
        return r.stdout.strip(), sorted(p.relative_to(out).as_posix() for p in out.rglob("*") if p.is_file()), r.stderr
    teacher = [f"narration/{ONE}/audio/ch1.m4a"]
    make(); o, fs, _ = site(); ok("build: the approved voice stays, all of it, and the page is told its stories", o == f"page: [{ONE},{TWO}]" and "narration/app-voice.json" in fs and len(fs) > 4, (o, fs))
    d = make(); newer(d); o, fs, e = site(); back(); lst = json.loads((pathlib.Path(t) / "site/narration/app-voice.json").read_text()) if "narration/app-voice.json" in fs else {}
    ok("build: the corrected story's clips go out of the files and of the list, the other story's stay, the page is told only it", o == f"page: [{TWO}]" and not any(f.startswith(f"narration/{ONE}/app/") for f in fs) and any(f.startswith(f"narration/{TWO}/app/ch") for f in fs) and list(lst.get("stories", {})) == [TWO] and f"narration/{ONE}/audio/ch1.m4a" in fs, (o, fs, lst))
    first(make()).write_bytes(b"x"); o, fs, e = site(); ok("build: a refused voice is gone whole, the teacher's recording stays, the build goes on, the page is told none, the log says why", o == "page: []" and fs == teacher and "NOT published" in e, (o, fs, e))
    g = app / "tools/voice_gate.py"; g.write_text("print('al-asad-wa-al-far', flush=True)\nraise SystemError('broken')\n"); make(); o, fs, e = site(); ok("build: a gate that breaks lets nothing through", o == "page: []" and fs == teacher, (o, fs))

    # the hosted page's own list
    page = pathlib.Path(t) / "reader.html"; html = (SRC / "prototype/reader.html").read_text(encoding="utf-8")
    html = re.sub(r"(?m)^const VOICE377 = \[[^\]]*\];\n", "", html); k = html.index("\nconst GRAMMAR = "); k = html.index("\n", k + 1) + 1   # where tools/build_prototype.py has it: a line of the data, after GRAMMAR (pubsplit reads STORIES up to GRAMMAR)
    html = html[:k] + 'const VOICE377 = ["old-story"];\n' + html[k:]; page.write_text(html, encoding="utf-8"); got = []
    for v in (f"{ONE},{TWO}", "", None):
        out = pathlib.Path(t) / "split"; shutil.rmtree(out, ignore_errors=True); env = {k: x for k, x in os.environ.items() if not k.startswith("QISSA_")}; env.update({} if v is None else {"QISSA_VOICE377": v})
        r = subprocess.run([sys.executable, str(HERE / "tools/pubsplit.py"), str(page), str(out)], capture_output=True, text=True, env=env); got.append(re.findall(r"(?m)^const VOICE377 = (\[[^\]]*\]);", "\n".join(p.read_text(encoding="utf-8") for p in out.glob("*/d*.js"))) or r.stderr[-300:])
    ok("page: the hosted copy names the stories the gate allowed, none when it refused; without the gate's answer the list stays", got == [[f'["{ONE}","{TWO}"]'], ["[]"], ['["old-story"]']], got)
print(f"voice_gate_test: {fails} failed" if fails else "voice_gate_test: all passed"); sys.exit(bool(fails))
