#!/usr/bin/env python3
"""ar_font.py — the one Arabic face of the app (v491-DSA).

    FACE below is the ONE place that says which face the reader and the entrance page are set in. To change it: FACE = "amiri", then
        python3 tools/build_prototype.py
    and look at the pages again (DESIGN.md §4: the line heights and the underline's distance were set for Noto Naskh Arabic).

What the build does with it (tools/build_prototype.py calls stamp()):
    prototype/reader.html    <style id="arfont491">: two @font-face rules with the files' own bytes as data URIs, the fallback, --ar-font, --ul-off
    prototype/welcome.html   the same rules with the addresses of the files in prototype/fonts/
    tools/pubsplit.py        takes the bytes out of the page again and writes fonts/<name>-<weight>-<hash>.woff2 for the hosted copy
                             (QISSA_FONT_INLINE=1, the APK: they stay in the page)
The files are the «arabic» subsets of the npm packages @fontsource/noto-naskh-arabic 5.3.1 and @fontsource/amiri, byte for byte, under their own names;
both are under the SIL Open Font License 1.1, whose text stands beside them (OFL-<face>.txt) and goes with the site.

    python3 tools/ar_font.py --check     no code point of the page's Arabic is missing in the face, the files are the ones below (the build runs it too)
    python3 tools/ar_font.py --scan      re-writes prototype/fonts/faces.json (what each file draws) from the files — needs fonttools and brotli
Standard library only, except --scan.
"""
import base64, hashlib, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / "prototype/fonts"

FACE = "noto-naskh-arabic"

# up / down: the file's own ascent and descent in % of the size (hhea = typo), given to the fallback too, so that a line is as high before the file is
# there as after it. ul: where a word's underline stands, under the marks. lacks: code points of the page the face does not draw (the device's face does).
FACES = {
    "noto-naskh-arabic": {"family": "Noto Naskh Arabic", "files": {400: "noto-naskh-arabic-400-9cc2d2e90f.woff2", 700: "noto-naskh-arabic-700-d2d8e6b155.woff2"},
                          "by": "© 2022 The Noto Project Authors", "up": 106.9, "down": 63.4, "wide": 1.0, "ul": ".46em", "lacks": ""},
    "amiri": {"family": "Amiri", "files": {400: "amiri-400-9abf8a10b4.woff2", 700: "amiri-700-c775d9f8c3.woff2"},
              "by": "© 2010-2022 The Amiri Project Authors", "up": 112.4, "down": 63.4, "wide": .8846, "ul": ".7em", "lacks": "FD40 FEFF"},
}
# The device's own face stands in until the file is there (font-display: swap). size-adjust makes it as wide as Noto Naskh over the 112,041 words of the
# shelf; only the two faces of the build machine could be measured, the others keep their own size.
FALLBACK = [("FreeSerif", ["FreeSerif"], 1.0915), ("DejaVu Sans", ["DejaVu Sans", "DejaVuSans"], .8609),
            ("device", ["Geeza Pro", "GeezaPro", "NotoNaskhArabic-Regular", "Noto Naskh Arabic UI", "Droid Arabic Naskh", "Traditional Arabic", "Times New Roman"], 1.0)]
OPEN, CLOSE = "/*ARFONT491[*/", "/*]ARFONT491*/"


def face():
    return FACES[FACE]


def css(address):
    """The generated rules; address(weight, file name) = the text inside url(…)."""
    f = face()
    pct = lambda x: f"{x:.2f}".rstrip("0").rstrip(".") + "%"
    out = [f"/* {f['family']} {f['by']}, SIL Open Font License 1.1 (fonts/OFL-{FACE}.txt, https://openfontlicense.org). Written by tools/ar_font.py */"]
    for w, name in f["files"].items():
        out.append(f'@font-face{{font-family:"{f["family"]}";font-style:normal;font-weight:{w};font-display:swap;src:url({address(w, name)}) format("woff2")}}')
    names = []
    for n, local, wide in FALLBACK:
        k = wide * f["wide"]; names.append(f"Qissa fallback {n}")
        out.append(f'@font-face{{font-family:"{names[-1]}";src:' + ",".join(f'local("{x}")' for x in local)
                   + f";size-adjust:{pct(100 * k)};ascent-override:{pct(f['up'] / k)};descent-override:{pct(f['down'] / k)};line-gap-override:0%}}")
    # the measured ones last: a phone or a desktop has its own face; where there is none, FreeSerif or DejaVu draws
    fam = ", ".join(f'"{x}"' for x in [f["family"], names[-1], *names[:-1], "Geeza Pro", "Traditional Arabic"])
    out.append(f":root{{--ar-font:{fam},serif;--ul-off:{f['ul']}}}")
    # a story drawn before the file was there keeps the fallback until something is drawn anew (Files491.draw): no line breaks again while it is read
    out.append(f"body.late491{{--ar-font:{fam.split(', ', 1)[1]},serif}}")
    return "\n".join(out)


def inline():
    return css(lambda w, n: "data:font/woff2;base64," + base64.b64encode((DIR / n).read_bytes()).decode())


def linked():
    return css(lambda w, n: f'"fonts/{n}"')


def put(html, text):
    """html with the generated rules between the two marks; a page without them (an older one) is given back as it is."""
    i, j = html.find(OPEN), html.find(CLOSE)
    return html if i < 0 or j < i else html[:i + len(OPEN)] + "\n" + text + "\n" + html[j:]


def points(ranges):
    out = set()
    for r in ranges.split():
        a, _, z = r.partition("-")
        out.update(range(int(a, 16), int(z or a, 16) + 1))
    return out


ARABIC = lambda u: 0x600 <= u <= 0x6FF or 0x750 <= u <= 0x77F or 0x870 <= u <= 0x8FF or 0xFB50 <= u <= 0xFDFF or 0xFE70 <= u <= 0xFEFF


def missing(*texts):
    """{code point: weights that lack it} over every Arabic code point of the texts; also: the files are the ones faces.json was read from."""
    f, book = face(), json.loads((DIR / "faces.json").read_text(encoding="utf-8"))
    want = {ord(c) for t in texts for c in set(t) if ARABIC(ord(c))} - points(f["lacks"])
    out = {}
    if not (DIR / f"OFL-{FACE}.txt").is_file():
        raise SystemExit(f"ar_font: the licence text fonts/OFL-{FACE}.txt is missing")
    for w, n in f["files"].items():
        h = hashlib.sha256((DIR / n).read_bytes()).hexdigest()
        if h[:10] not in n or book.get(n, {}).get("sha256") != h:
            raise SystemExit(f"ar_font: {n} is not the file faces.json was read from (python3 tools/ar_font.py --scan)")
        for u in sorted(want - points(book[n]["draws"])):
            out.setdefault(f"{u:04X}", []).append(w)
    return out, len(want)


def require(*texts):
    """The build's check: a page with an Arabic letter or mark its face cannot draw is not built."""
    bad, n = missing(*texts)
    if bad:
        raise SystemExit(f"ar_font: {face()['family']} does not draw {len(bad)} of the page's {n} Arabic code points: "
                         + ", ".join(f"U+{u} ({'/'.join(map(str, w))})" for u, w in list(bad.items())[:12]))
    return n


def scan():
    from fontTools.ttLib import TTFont
    out = {}
    for p in sorted(DIR.glob("*.woff2")):
        t = TTFont(p); r = []
        for u in sorted(t.getBestCmap()):
            if r and r[-1][1] == u - 1: r[-1][1] = u
            else: r.append([u, u])
        out[p.name] = {"name": t["name"].getDebugName(1), "version": t["name"].getDebugName(5), "bytes": p.stat().st_size,
                       "sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "draws": " ".join("%04X" % a if a == z else "%04X-%04X" % (a, z) for a, z in r)}
    (DIR / "faces.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"faces.json: {len(out)} files")


if __name__ == "__main__":
    if "--scan" in sys.argv:
        scan()
    else:
        n = require((ROOT / "prototype/reader.html").read_text(encoding="utf-8"), (ROOT / "prototype/welcome.html").read_text(encoding="utf-8"))
        print(f"{face()['family']}: {n} Arabic code points on the page, 0 missing in {len(face()['files'])} weights")
