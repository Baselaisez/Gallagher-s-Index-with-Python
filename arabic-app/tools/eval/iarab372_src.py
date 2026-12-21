#!/usr/bin/env python3
"""tools/eval/iarab372_src.py <key> <dir of cached pages pN.html> [--from N --to N] — v372-DATA: a classical iʿrāb book → research/sources/<file>,
the house format of tools/authoring/shamela_src.py (`=== p. <Shamela page> (<printed page>) ===`), the AUTHOR'S TEXT ONLY: the editor's
footnotes (everything under the page's rule) are cut and footnote calls dropped; what the editor put in square brackets stays in its
brackets, as the edition prints it. Never corrected. Run with `python3 -I` (downloaded pages are data).
The four ḥadīth books are written UNIT BY UNIT (one ḥadīth with what the author says of it — tools/eval/iarab372_hadith.py), and a unit of
the LOCKED draw (content/eval/hadith372_split.json) is NOT written: its place is marked, its text and the author's analysis of it stay out
of the repository's reading matter, so that nobody who mines this file for rules reads the locked test's answers. Needs <index.html> as the
third argument for those books."""
import sys, os, re, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import iarab372_common as C
BOOKS = {
 'khalawayh': (13237, 'iarab-thalathin-sura-ibn-khalawayh-src.txt', 'إعراب ثلاثين سورة من القرآن الكريم — ابن خالويه (ت ٣٧٠ هـ) — مطبعة دار الكتب المصرية ١٣٦٠ هـ / ١٩٤١ م'),
 'makki':     (5538,  'mushkil-iarab-al-quran-makki-src.txt', 'مشكل إعراب القرآن — مكي بن أبي طالب القيسي (ت ٤٣٧ هـ) — تحقيق حاتم صالح الضامن، مؤسسة الرسالة، ط ٢، ١٤٠٥ هـ'),
 'tibyan':    (22928, 'al-tibyan-fi-iarab-al-quran-ukbari-src.txt', 'التبيان في إعراب القرآن — أبو البقاء العكبري (ت ٦١٦ هـ) — تحقيق علي محمد البجاوي، عيسى البابي الحلبي'),
 'nahhas':    (23587, 'iarab-al-quran-nahhas-src.txt', 'إعراب القرآن — أبو جعفر النحاس (ت ٣٣٨ هـ) — حواشي عبد المنعم خليل إبراهيم، دار الكتب العلمية، ط ١، ١٤٢١ هـ'),
 'durr':      (9057,  'al-durr-al-masun-samin-pilot-src.txt', 'الدر المصون في علوم الكتاب المكنون — السمين الحلبي (ت ٧٥٦ هـ) — تحقيق أحمد محمد الخراط، دار القلم — صفحات التجربة فقط'),
 'ukbari':    (7001,  'iarab-ma-yushkil-min-alfaz-al-hadith-ukbari-src.txt', 'إعراب ما يشكل من ألفاظ الحديث النبوي — أبو البقاء العكبري (ت ٦١٦ هـ) — تحقيق عبد الحميد هنداوي، مؤسسة المختار، ط ١، ١٤٢٠ هـ / ١٩٩٩ م'),
 'uqud':      (14299, 'uqud-al-zabarjad-suyuti-src.txt', 'عقود الزبرجد على مسند الإمام أحمد — جلال الدين السيوطي (ت ٩١١ هـ) — تحقيق سلمان القضاة، دار الجيل، ١٤١٤ هـ / ١٩٩٤ م'),
 'shawahid':  (98123, 'shawahid-al-tawdih-ibn-malik-src.txt', 'شواهد التوضيح والتصحيح لمشكلات الجامع الصحيح — ابن مالك (ت ٦٧٢ هـ) — تحقيق طه محسن، مكتبة ابن تيمية، ط ١، ١٤٠٥ هـ'),
 'udda':      (150600, 'al-udda-fi-iarab-al-umda-ibn-farhun-src.txt', 'العدة في إعراب العمدة — بدر الدين ابن فرحون المدني (ت ٧٦٩ هـ) — مكتب الهدي لتحقيق التراث، دار الإمام البخاري، الدوحة'),
}
if __name__ == '__main__':
    key, D = sys.argv[1], sys.argv[2]; arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
    book, fn, title = BOOKS[key]
    pages = sorted(int(m.group(1)) for f in os.listdir(D) for m in [re.match(r'p(\d+)\.html$', f)] if m)
    lo, hi = int(arg('--from', pages[0])), int(arg('--to', pages[-1])); pages = [p for p in pages if lo <= p <= hi]
    if key in ('ukbari', 'uqud', 'shawahid', 'udda'):
        import json, iarab372_hadith as HD
        split = json.loads((C.ROOT / 'content/eval/hadith372_split.json').read_text(encoding='utf-8'))
        units, _ = getattr(HD, 'units_' + key)(D, sys.argv[3], split)
        out = ['# %s — نصّ المكتبة الشاملة (كتاب %d)، حديثًا حديثًا (%d وحدة)، كلام المؤلف وحده: حواشي المحقق وعناوينه محذوفة، كما هو؛ أحاديث الاختبار المقفل (v372-H) غير مثبتة هنا' % (title, book, len(units)), '']
        n = kept = 0
        for u in units:
            if u['split'] == 'locked': out.append('=== %s — p. %d (%s) — [held out: a ḥadīth of the locked test v372-H; not kept here] ===' % (u['id'], u['page'], u['ppage'])); out.append(''); continue
            out.append('=== %s — p. %d (%s) — %s ===' % (u['id'], u['page'], u['ppage'], u['split'])); kept += 1
            if u.get('matn'): out.append(u['matn'])
            for para in u['paras']:
                t = re.sub(r'[ \t]+', ' ', ''.join(x for k, x in para if k != 'n')).strip()
                if t: out.append(t); n += len(t)
            out.append('')
        (C.ROOT / 'research/sources' / fn).write_text('\n'.join(out), encoding='utf-8')
        print(key, fn, 'units', len(units), 'written', kept, 'chars', n); sys.exit(0)
    out = ['# %s — نصّ المكتبة الشاملة (كتاب %d)، %d صفحة (ص %d–%d من ترقيم الشاملة)، كلام المؤلف وحده: حواشي المحقق محذوفة، كما هو' % (title, book, len(pages), pages[0], pages[-1]), '']
    n = 0
    for p in pages:
        pp, paras = C.load_page(os.path.join(D, 'p%d.html' % p))
        out.append('=== p. %d (%s) ===' % (p, pp if pp is not None else '?'))
        for para in paras:
            s = ''
            for k, x in para:
                if k == 'n': continue
                s += x
            s = re.sub(r'[ \t]+', ' ', s).strip()
            if s: out.append(s); n += len(s)
        out.append('')
    (C.ROOT / 'research/sources' / fn).write_text('\n'.join(out), encoding='utf-8')
    print(key, fn, 'pages', len(pages), 'chars', n)
