#!/usr/bin/env python3
"""qatr_src.py [pages dir] — v368-Q (tag qatr368): Ibn Hishām's «شرح قطر الندى وبل الصدى» (Shamela 6970, 309 pages cached one per
Shamela page) → research/sources/sharh-qatr-al-nada-src.txt. Run with `python3 -I`.

The words are the e-text's, verbatim (tools/authoring/shamela_src.py's reading of a page: tags dropped, entities decoded, runs of
blanks → one). The e-text marks the matn with a standalone «ص» and the sharḥ with a standalone «ش»; this converter only BREAKS a
paragraph at those marks (a blank becomes a line break — no letter added, dropped or moved) and puts OUR marker lines before a run:
    --- matn ---      the lines that follow are the matn (Qaṭr al-Nadā), to the next marker line or page header;
    --- sharh ---     the sharḥ resumes (also the state at every page header unless a marker says otherwise);
    --- heading ---   the ONE line that follows is a section title (the editor's: Shamela's table of the book, which the e-text
                      prints where the section opens — often at the foot of the page before — plus the four titles EXTRA_HEADINGS
                      the table does not list), then the earlier state resumes.
The e-text drops two marks; the marker lines there are ours, placed by the matn's own words (FIXES below), the text untouched.
"""
import os, re, html, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
DL = "/tmp/claude-0/-home-user-Gallagher-s-Index-with-Python/612c64cf-e6b9-547d-9c53-f32b7b6377b6/scratchpad/newsrc/dl/6970"
OUT = os.path.join(ROOT, "research/sources/sharh-qatr-al-nada-src.txt")
HEAD = ("# شرح قطر الندى وبل الصدى — ابن هشام الأنصاري (ت ٧٦١ هـ) — نصّ المكتبة الشاملة (كتاب 6970)، ٣٠٩ صفحات، كما هو (ضبطه آليّ: الحروف هي الشاهد)\n"
        "# === p. <Shamela page> (<printed page>) [<Shamela's section>] ===   «--- matn ---» / «--- sharh ---» / «--- heading ---»: our marker lines\n"
        "# (tools/authoring/qatr_src.py): the e-text's own «ص» / «ش» open the matn / the sharḥ; a paragraph is only broken at them.\n"
        "# Marks the e-text drops, supplied as marker lines only: p. 97 — the matn «وظرفا منصوبا نحو … محذوفين» has no «ص»; p. 137 — the sharḥ opens the page with no «ش».")
HAR = re.compile(r'[ً-ْٰـ]')
def key(s): return re.sub(r'[أإآٱ]', 'ا', HAR.sub('', s)).replace('ى', 'ي').replace('ة', 'ه')
# (shamela page, kind, the first words (letters) of the run whose mark the e-text dropped; '' = the page's first paragraph)
EXTRA_HEADINGS = ["المفعول به", "العلة الثانية التركيب", "العلة الرابعة التعريف", "العلة الثامنة الزيادة"]
FIXES = [(97, "matn", "وظرفا منصوبا نحو والركب اسفل منكم"), (137, "sharh", "")]

def txt(x):
    x = re.sub(r'<a [^>]*class="btn_tag[^>]*>.*?</a>', '', x, flags=re.S)
    x = re.sub(r'<br\s*/?>', '\n', x)
    x = html.unescape(re.sub(r'<[^>]+>', '', x))
    return re.sub(r'[ \t ]+', ' ', x).strip()

def pages(d):
    for p in sorted(int(f[1:-5]) for f in os.listdir(d) if re.fullmatch(r'p\d+\.html', f)):
        s = open(f"{d}/p{p}.html", encoding="utf-8", errors="ignore").read()
        m = re.search(r'<div class="nass[^"]*"[^>]*data-page-num="([^"]*)"[^>]*>(.*?)</div>\s*<div id="appended_pages">', s, re.S)
        if not m: continue
        t = re.search(r'<title>(.*?)</title>', s, re.S); t = html.unescape(t.group(1)) if t else ""
        parts = [x.strip() for x in t.split(" - ")]
        sec = parts[-2] if len(parts) >= 4 else ""
        body = re.split(r'<hr[^>]*>', m.group(2), maxsplit=1)[0]
        yield p, m.group(1), sec, [y for y in (txt(x) for x in re.findall(r'<p[^>]*>(.*?)</p>', body, re.S)) if y]

def main():
    d = next((a for a in sys.argv[1:] if os.path.isdir(a)), DL)
    out = [HEAD, ""]; state = "sharh"; n = marks = 0; fixed = set(); P = list(pages(d))
    hk = lambda x: key(re.sub(r'[\[\]()]', '', x)).strip()
    titles = {hk(sec) for _, _, sec, _ in P} | {hk(x) for x in EXTRA_HEADINGS}
    for p, pr, sec, paras in P:
        out.append(f"=== p. {p} ({pr}) [{sec}] ==="); cur = "sharh"; n += 1
        def emit(kind, line):
            nonlocal cur
            if kind != cur: out.append(f"--- {kind} ---"); cur = kind
            out.append(line)
        for k, para in enumerate(paras):
            if hk(para) in titles and (k > 0 or p == 1 or hk(para) == hk(sec)):     # a section title where the section opens
                out.append("--- heading ---"); out.append(para); cur = "heading"; continue
            for fp, fk, first in FIXES:
                if fp == p and (fp, fk) not in fixed:
                    if first == "" and k == 0: state = fk; fixed.add((fp, fk))
                    elif first and first in key(para):
                        j = key(para).index(first); c = len(key(para)[:j].split(" ")) - 1; toks = para.split(" ")
                        assert key(" ".join(toks[c:])).startswith(first)
                        if c: emit(state, " ".join(toks[:c]))
                        state = fk; fixed.add((fp, fk)); para = " ".join(toks[c:])
            seg = []
            for t in para.split(" "):
                if t in ("ص", "ش"):
                    if seg: emit(state, " ".join(seg))
                    want = "matn" if t == "ص" else "sharh"
                    assert want != state, (p, t, "the marks do not alternate")
                    state = want; seg = [t]; marks += 1
                else: seg.append(t)
            if seg: emit(state, " ".join(seg))
        out.append("")
    assert len(fixed) == len(FIXES), fixed
    open(OUT, "w", encoding="utf-8").write("\n".join(out))
    print(n, "pages,", marks, "marks ->", OUT, os.path.getsize(OUT))
if __name__ == "__main__": main()
