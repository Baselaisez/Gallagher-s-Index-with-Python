# -*- coding: utf-8 -*-
"""One command from edited content to a shippable build.

    python3 tools/release.py            # gates + build + smoke + sw bump
    python3 tools/release.py --check    # gates only, no sw bump

Runs the whole loop CLAUDE.md describes, in order, stopping at the first
failure: validate every package -> rebuild both readers -> browser smoke
suite -> i18n gate -> canon audit -> Dart model verification -> PWA suite ->
bump the service-worker cache. This is what makes weekly/monthly content
drops routine: author a chapter, run release.py, commit what it touched.

Environment: NODE_PATH must reach a playwright-core install and
CHROMIUM_PATH a Chromium binary for the two browser suites; set QISSA_SKIP
to a comma list (e.g. "smoke,pwa,dart") to skip suites the machine cannot
run — skipped suites are reported loudly, never silently.
"""
import os, re, subprocess, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKIP = set(filter(None, os.environ.get("QISSA_SKIP", "").split(",")))
CHECK_ONLY = "--check" in sys.argv

# (v368-ML) the refit chain, whole and in order. A content wave that skips it ships models fitted on yesterday's corpus: the reader
# then finds «no IrabModel for this corpus», refits in its first tasks, and seven speed checks fail for that one reason (v366 landing).
# Every model gate below names this chain when it blocks, and the IrabModel gate now runs BEFORE the smoke suite, not after it.
REFIT = ("python3 tools/build_prototype.py && node tools/gen_irab_model.js && python3 tools/build_prototype.py && node tools/gen_drills.js"
         " && python3 -m qissa_core.ml_engine && python3 tools/ml/train_bab.py && node tools/ml/figure_feats.js > content/models/figure_feats.json"
         " && python3 tools/ml/train_figures.py && python3 tools/build_prototype.py")

def run(label, cmd, cwd=ROOT, hint=None):
    print(f"\n=== {label} ===")
    r = subprocess.run(cmd, cwd=cwd)
    if r.returncode != 0:
        print(f"\nRELEASE BLOCKED at: {label}")
        if hint: print(hint)
        sys.exit(1)

STALE = "A shipped model does not match the corpus or the engines. Run the refit chain, then release again:\n  " + REFIT

def main():
    # 1. every package validates
    pkgs = sorted((ROOT / "content/samples").iterdir()) + \
           [ROOT / "content/user-uploads/deeds-are-by-intentions"]
    for p in pkgs:
        if p.is_dir():
            run(f"validate {p.name}", [sys.executable, "tools/validate_content.py", str(p)])

    # 2. both readers rebuild
    # (v324) CI runs the qissa_core unit tests and the release did not: the masdar tendencies file is fitted on the
    # lexicon, so a new story's verbs move it — release caught nothing and CI went red. Same gate, both places now.
    run("qissa_core tests", [sys.executable, "-m", "unittest", "discover", "-s", "qissa_core/tests", "-t", "."])
    # (v365-F fix365) the two offline-trained models are golden files like the IrabModel: refit and compared, a drift is named
    run("bab model", [sys.executable, "tools/ml/train_bab.py", "--check"], hint=STALE)
    run("figure model", [sys.executable, "tools/ml/train_figures.py", "--check"], hint=STALE)
    # (v368-ML) the closed-class spelling table in the page's code is the shelf's own majority spelling, entry by entry (2 s, no browser):
    # new forms a content wave brings are reported, a majority that moved blocks
    run("closed-class spellings", [sys.executable, "tools/ml/gen_closed_spell.py", "--check"],
        hint="Run `python3 tools/ml/gen_closed_spell.py --write` and read the diff of Closed368.T in prototype/reader.html.")
    run("build main reader", [sys.executable, "tools/build_prototype.py"])
    # (v368-ML) the shipped IrabModel against a fresh fit in the page just built — BEFORE the smoke suite: a stale model is one
    # named failure here (25 s) instead of seven speed checks forty minutes later. Needs the browser, so it shares the smoke skip.
    if "smoke" not in SKIP:
        run("irab model", ["node", "tools/gen_irab_model.js", "--check"], hint=STALE)
    hadith = ROOT / "content/user-uploads/deeds-are-by-intentions"
    (hadith / "reader.html").write_bytes((ROOT / "prototype/reader.html").read_bytes())
    run("build hadith reader", [sys.executable, "tools/build_prototype.py",
                                "--package", str(hadith), "--html", str(hadith / "reader.html")])

    # 3. browser suites
    if "smoke" not in SKIP:
        run("smoke suite", ["node", "tools/smoke_test.js"])
        # The generated drill bank is a GOLDEN FILE: a pure function of the
        # engines, committed so that any change moving a single derived cell
        # shows up as a named diff rather than as silence.
        run("drill bank", ["node", "tools/gen_drills.js", "--check"])
        # (wave 136) the shipped IrabModel is a golden file too: refit in the page and compared weight for weight — (v368-ML) moved
        # before the smoke suite, see above
    else:
        print("\n!!! SKIPPED smoke suite (QISSA_SKIP)")

    # (v349) the app's own voice is rendered for the whole shelf at DEPLOY time (the Pages workflow, tools/voice_app.py --out);
    # the repository keeps one sample story for the smoke suite, which must match the text it reads (regenerate it with
    # `python3 tools/voice_app.py --package content/samples/al-asad-wa-al-far`: node + `npm ci` + ffmpeg)
    run("app voice sample current", [sys.executable, "tools/voice_app.py", "--verify", "--package", "content/samples/al-asad-wa-al-far"])

    # 4. text gates
    run("i18n gate", [sys.executable, "tools/check_i18n.py"])
    run("canon audit", [sys.executable, "tools/check_canon.py", "--strict"])
    run("nothing is lost (tree: stories, notes, rule tables)", [sys.executable, "tools/inventory.py", "--check", "--files-only"])   # (v356-G) the page half runs in the smoke suite

    # 5. the Dart data layer must not drift
    if "dart" not in SKIP:
        dart = os.environ.get("DART_BIN", "dart")
        run("dart models", [dart, "flutter/tool/verify_models.dart", "content"])
    else:
        print("\n!!! SKIPPED dart models (QISSA_SKIP)")

    if "pwa" not in SKIP:
        run("pwa suite", ["node", "tools/pwa_test.js"])
    else:
        print("\n!!! SKIPPED pwa suite (QISSA_SKIP)")

    # 6. bump the service worker so every deploy invalidates the old cache
    if not CHECK_ONLY:
        sw = ROOT / "prototype/sw.js"
        text = sw.read_text(encoding="utf-8")
        m = re.search(r"const CACHE = 'qissa-v(\d+)';", text)
        if not m:
            print("cannot find CACHE version in sw.js"); sys.exit(1)
        nxt = int(m.group(1)) + 1
        sw.write_text(text.replace(m.group(0), f"const CACHE = 'qissa-v{nxt}';"),
                      encoding="utf-8")
        print(f"\nsw.js cache -> qissa-v{nxt}")

    print("\nALL GATES GREEN — commit from the repo root and push.")

if __name__ == "__main__":
    main()
