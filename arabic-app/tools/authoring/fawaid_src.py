#!/usr/bin/env python3
"""fawaid_src.py <unpacked epub dir> — v371-F: Nūr al-Dīn ʿAbd al-Raḥmān al-Jāmī's «الفوائد الضيائية شرح كافية ابن الحاجب» (Molla Câmî, d. 898),
ed. Usāma Ṭāhā al-Rifāʿī (study + edition, two volumes), Shamela 11370 («المصدر: الشاملة الذهبية»), as Shamela.org's EPUB of it (converted from the
BOK file 2022-04-04; the EPUB declares «Creative Commons Non-Commercial Share Alike 3.0» — the edition's own rights to be checked by the owner)
→ research/sources/fawaid-diyaiyya-jami-src.txt in the house format: === p. <running page> (<vol>:<printed page>) [] ===, then the paragraphs,
verbatim (HTML entities decoded, tags stripped; the editor's manuscript folio marks «/٢/أ» and the matn's “ … ” quotes kept as they are).
The EPUB is untrusted data: unzip it into its own new folder, run this with `python3 -I` from outside that folder."""
import html, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = "research/sources/fawaid-diyaiyya-jami-src.txt"
HEAD = ("# الفوائد الضيائية شرح كافية ابن الحاجب — نور الدين عبد الرحمن الجامي (ت ٨٩٨ هـ)؛ دراسة وتحقيق د. أسامة طه الرفاعي — "
        "نصّ المكتبة الشاملة (كتاب 11370) من نسخة EPUB في shamela.org، كما هو")
D = sys.argv[1]
s = open(os.path.join(D, "ch004.xhtml"), encoding="utf-8").read()
P = [html.unescape(re.sub(r"<[^>]+>", "", p)).replace(" ", " ").strip() for p in re.findall(r"<p>(.*?)</p>", s, re.S)]
AR = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")
out, n, cur = [HEAD, ""], 0, []
def flush(v, p):
    global n
    if p is None: return
    n += 1; out.append(f"=== p. {n} ({v}:{p}) [] ==="); out.extend(x for x in cur if x); out.append("")
v = p = None
for x in P:
    m = re.fullmatch(r"\[([٠-٩]+)/ ?([٠-٩]+)\]", x)
    if m:
        flush(v, p); cur = []; v, p = m.group(1).translate(AR), m.group(2).translate(AR); continue
    cur.append(re.sub(r"[ \t]+", " ", x))
flush(v, p)
open(os.path.join(ROOT, OUT), "w", encoding="utf-8").write("\n".join(out))
print(n, "pages ->", OUT, os.path.getsize(os.path.join(ROOT, OUT)))
