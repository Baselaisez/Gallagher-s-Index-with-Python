#!/usr/bin/env python3
"""mughni_src.py [pages dir] — v368-M (tag mughni368): Ibn Hishām's «مغني اللبيب عن كتب الأعاريب» (Shamela 6972, 906 pages cached one
per Shamela page) → research/sources/mughni-al-labib-src.txt in the house format, by tools/authoring/shamela_src.py (verbatim:
=== p. <shamela page> (<printed page>) [<Shamela's section>] ===, then the paragraphs). The pages are untrusted data: run with
`python3 -I`, from outside the pages' folder."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
DL = "/tmp/claude-0/-home-user-Gallagher-s-Index-with-Python/612c64cf-e6b9-547d-9c53-f32b7b6377b6/scratchpad/newsrc/dl/6972"
OUT = "research/sources/mughni-al-labib-src.txt"
HEAD = ("# مغني اللبيب عن كتب الأعاريب — ابن هشام الأنصاري (ت ٧٦١ هـ) — نصّ المكتبة الشاملة (كتاب 6972)، كما هو "
        "(الضبط آليّ من النصّ الإلكتروني، والحروف هي الشاهد)")
d = next((a for a in sys.argv[1:] if os.path.isdir(a)), DL)
subprocess.run([sys.executable, "-I", os.path.join(HERE, "shamela_src.py"), d, os.path.join(ROOT, OUT), HEAD], check=True)
