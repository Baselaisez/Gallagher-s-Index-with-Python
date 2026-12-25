#!/usr/bin/env python3
"""jana_src.py [pages dir] — v365-N (tag jana365): al-Murādī's «الجنى الداني في حروف المعاني» (Shamela 26099, 604 pages cached
one per Shamela page) → research/sources/al-jana-al-dani-src.txt in the house format, by tools/authoring/shamela_src.py (verbatim:
=== p. <shamela page> (<printed page>) [<Shamela's section>] ===, then the paragraphs). Run with `python3 -I`. Also:
`jana_src.py qatr` → Ibn Hishām's «شرح قطر الندى» (Shamela 6970) → research/sources/sharh-qatr-al-nada-src.txt."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
DL = "/tmp/claude-0/-home-user-Gallagher-s-Index-with-Python/612c64cf-e6b9-547d-9c53-f32b7b6377b6/scratchpad/newsrc/dl"
BOOKS = {
    "jana": ("26099", "research/sources/al-jana-al-dani-src.txt",
             "# الجنى الداني في حروف المعاني — ابن أم قاسم المرادي (ت ٧٤٩ هـ) — نصّ المكتبة الشاملة (كتاب 26099)، ٦٠٤ صفحات "
             "(المطبوعة ص ١٩–٦٢٢)، كما هو، غير مضبوط"),
    "qatr": ("6970", "research/sources/sharh-qatr-al-nada-src.txt",
             "# شرح قطر الندى وبل الصدى — ابن هشام الأنصاري (ت ٧٦١ هـ) — نصّ المكتبة الشاملة (كتاب 6970)، كما هو"),
}
which = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] in BOOKS else "jana"
bid, out, head = BOOKS[which]
d = next((a for a in sys.argv[1:] if os.path.isdir(a)), f"{DL}/{bid}")
subprocess.run([sys.executable, "-I", os.path.join(HERE, "shamela_src.py"), d, os.path.join(ROOT, out), head], check=True)
