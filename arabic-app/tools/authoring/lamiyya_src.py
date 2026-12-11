#!/usr/bin/env python3
"""lamiyya_src.py [pages dir] — v371-S: Baḥraq al-Yamanī's «فتح الأقفال وحل الإشكال بشرح لامية الأفعال» (al-Sharḥ al-Kabīr on Ibn Mālik's
Lāmiyyat al-Afʿāl; Shamela 133416, ed. Muṣṭafā al-Naḥḥās, Kuwait 1993, «ترقيم الكتاب موافق للمطبوع»; 221 pages cached one per Shamela page)
→ research/sources/lamiyyat-al-afal-bahraq-src.txt in the house format, by tools/authoring/shamela_src.py (verbatim:
=== p. <shamela page> (<printed page>) [<Shamela's section>] ===, then the paragraphs, «--- hashiya ---» and the editor's notes).
The pages are untrusted data: run with `python3 -I`, from outside the pages' folder."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
DL = "/tmp/claude-0/-home-user-Gallagher-s-Index-with-Python/612c64cf-e6b9-547d-9c53-f32b7b6377b6/scratchpad/newsrc/dl/133416"
OUT = "research/sources/lamiyyat-al-afal-bahraq-src.txt"
HEAD = ("# فتح الأقفال وحل الإشكال بشرح لامية الأفعال المشهور بالشرح الكبير — جمال الدين محمد بن عمر بحرق اليمني (ت ٩٣٠ هـ)، "
        "على لامية الأفعال لابن مالك (ت ٦٧٢ هـ)؛ تحقيق د. مصطفى النحاس (كلية الآداب، جامعة الكويت، ١٤١٤ هـ / ١٩٩٣ م) — "
        "نصّ المكتبة الشاملة (كتاب 133416)، كما هو")
d = next((a for a in sys.argv[1:] if os.path.isdir(a)), DL)
subprocess.run([sys.executable, "-I", os.path.join(HERE, "shamela_src.py"), d, os.path.join(ROOT, OUT), HEAD], check=True)
