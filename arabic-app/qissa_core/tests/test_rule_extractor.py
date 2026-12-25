"""The rule extractor (v373-RULE): the record's parts on short statements, the readers, the probes' filters, the recall floors."""

import json
import unittest
from pathlib import Path

from qissa_core.ingestion_pipeline.schema import validate
from qissa_core.rule_extractor import SCHEMA, RuleExtractor, Vocabulary
from qissa_core.rule_extractor.argument import Argument
from qissa_core.rule_extractor.books import books
from qissa_core.rule_extractor.evaluate import recall
from qissa_core.rule_extractor.chapter import by_chapter, subjects
from qissa_core.rule_extractor.probes import ProbeBuilder, is_nisba, is_origin, is_tasgir
from qissa_core.rule_extractor.sources import BracketPageReader, HeadedShamelaReader, PagedLinesReader, PlainReader, ShamelaReader, TabledShamelaReader, reader_for
from qissa_core.rule_extractor.statements import StatementCutter
from qissa_core.rule_extractor.sources import Passage
from qissa_core.rule_extractor.text import Folded
from qissa_core.rule_extractor.turkish import TurkishExtractor

ROOT = Path(__file__).resolve().parents[2]


class RuleExtractorTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.voc = Vocabulary.load()
        cls.x = RuleExtractor(cls.voc)

    def read(self, ar, section=None):
        return self.x.statement(ar, section=section)

    def test_the_received_text_is_cut_not_retyped(self):
        f = Folded("وَالْفَاعِلُ «مَرْفُوعٌ» أَبَدًا")
        self.assertEqual([t.n for t in f.toks], ["والفاعل", "مرفوع", "ابدا"])
        self.assertEqual(f.cut(0, 1), "وَالْفَاعِلُ")
        self.assertEqual(f.cut(1, 3), "مَرْفُوعٌ» أَبَدًا")

    def test_a_ruling_with_its_condition(self):
        r = self.read("إذا خففت إن فالأكثر في لسان العرب إهمالها فتقول إن زيد لقائم", "إن وأخواتها")
        self.assertEqual(r.kind, "condition")
        self.assertEqual(r.conditions[0].split()[0], "إذا")
        self.assertIn("status", [x["id"] for x in r.rulings])
        self.assertEqual(r.examples, ["إن زيد لقائم"])

    def test_a_denied_ruling(self):
        r = self.read("ولا يجوز تقديم خبر ما دام عليها")
        self.assertIn({"id": "jaiz", "w": "يجوز", "neg": True}, r.rulings)

    def test_definition_list_school_exception(self):
        self.assertEqual(self.read("وَالتَّمْيِيزُ كُلُّ اسْمٍ نَكِرَةٍ مُتَضَمِّنٍ مَعْنَى مِنْ").kind, "definition")
        self.assertEqual(self.read("وَأَنْوَاعُ الْإِعْرَابِ أَرْبَعَةُ أَنْوَاعٍ: رَفْعٌ وَنَصْبٌ وَجَرٌّ وَجَزْمٌ").kind, "list")
        r = self.read("ويجوز تقديم الحال على صاحبها خلافا للكوفيين")
        self.assertIn("disagreement", r.kinds)
        self.assertTrue(r.schools)
        r = self.read("تحذف نون المثنى للإضافة إلا في ضرورة الشعر")
        self.assertIn("exception", r.kinds)
        r = self.read("لا يكون الحال إلا نكرة")
        self.assertFalse(r.exceptions)
        self.assertTrue(r.only)

    def test_the_passive_doer_is_no_exception(self):
        self.assertFalse(self.read("يرفع المفعول ما لم يسم فاعله").exceptions)

    def test_an_origin(self):
        r = self.read("وَ«مِيزَانٌ» أَصْلُهُ «مِوْزَانٌ» فَقُلِبَتِ الْوَاوُ يَاءً")
        self.assertEqual(r.origins, [{"w": "مِيزَانٌ", "asl": "مِوْزَانٌ"}])

    def test_kept_raw_with_the_reason(self):
        for ar in ("قال رحمه الله تعالى في أول كتابه الحمد لله", "هذا بيت من قصيدة لزهير"):
            r = self.read(ar)
            self.assertEqual((r.kind, r.kinds), ("raw", []))
            self.assertTrue(r.why_raw)

    def test_the_readers(self):
        self.assertIsInstance(reader_for("=== p. 1 (1:2) [باب] ===\nنص"), ShamelaReader)
        self.assertIsInstance(reader_for("# page 3\nنص"), PagedLinesReader)
        self.assertIsInstance(reader_for("\n".join("[٨%d] نص" % i for i in range(6))), BracketPageReader)
        self.assertIsInstance(reader_for("Fail nedir"), PlainReader)
        ps = ShamelaReader().read("=== p. 4 (1:5) [الفاعل] ===\nالفاعل مرفوع أبدا\n--- hashiya ---\n(١) كلام المحقق\n")
        self.assertEqual([(p.text, p.section, p.place(0)) for p in ps], [("الفاعل مرفوع أبدا", "الفاعل", (2, "1:5"))])

    def test_the_cutter(self):
        c = [s for _, s in StatementCutter().cut(Passage("الفاعل مرفوع. والمفعول منصوب؛ لأنه فضلة. «قال: لا. نعم» مثال."))]
        self.assertEqual(len(c), 3)
        self.assertIn("لأنه فضلة", c[1])

    def test_probes(self):
        self.assertTrue(is_tasgir("تَرْقُوَة", "تُرَيْقِيَة") and is_tasgir("قيمة", "قويمة") and not is_tasgir("جمع", "جميل") and not is_tasgir("كتاب", "كتيبة العدو"))
        self.assertTrue(is_nisba("مكة", "مكى") and is_nisba("عدى", "عدوى") and not is_nisba("زيد", "بكري"))
        self.assertTrue(is_origin("قَالَ", "قَوَلَ") and not is_origin("إِلَى", "لِذَهَابِ"))
        b = ProbeBuilder(self.voc)
        r = self.read("نحو جاء زيد راكبا فزيد فاعل وراكبا حال", "الحال")
        self.assertEqual([(p.t, p.w, p.strong) for p in b.nahw(r)], [("office", "زيد", True), ("office", "راكبا", True)])
        self.assertFalse(ProbeBuilder(self.voc, locked=lambda w: True).nahw(r))          # a locked stretch is never asked
        r = self.read("فتقول في عصفور عصيفير", "التصغير")
        self.assertEqual([(p.t, p.w, p.want) for p in b.pairs(r)], [("tasgir", "عصفور", "عصيفير")])

    def test_a_woven_commentary(self):
        """al-Jāmī (v374-QWD): “ … ” is the matn, ( … ) after «نحو / قولك» the example; each example's own office."""
        feed = books()["jami"].feeds[0]
        self.assertTrue(feed.woven and feed.strict_terms)
        rs = {r.id: r for r in self.x.file(feed, "jami")}
        self.assertFalse(self.x.voc.strict)                                        # the reader is as it was for the next book
        self.assertGreaterEqual(len(rs), 3900)
        self.assertTrue(all(feed.first <= r.line <= feed.last for r in rs.values()))
        about = {(a["ar"], a["term"]) for r in rs.values() for a in r.about or []}
        for x in (("ضربت زيدا قائما", "hal"), ("ما مررت بأحد إلا زيد", "badal"), ("نعم الرجل زيد", "fail")):
            self.assertIn(x, about)
        named = {(n["w"], n["term"]) for r in rs.values() for n in r.named}
        self.assertIn(("حاجتك", "khabar"), named)
        self.assertFalse(any("“" in e or "”" in e for r in rs.values() for e in r.examples))      # the matn is nobody's example

    def test_words_that_only_look_like_a_term(self):
        self.x.voc.strict = True
        try:
            for ar, no in (("ويختار النصب في حال الرفع", "hal"), ("وهذا القسم من التنوين يسمى الغالي", "qasam"), ("وفي تعريف الكلمة نظر", "marifa"), ("وتشترك في أربعة أمور", "amr")):
                self.assertNotIn(no, [m.concept.id for m in self.x.voc.mentions(Folded(ar))], ar)
            self.assertIn("hal", [m.concept.id for m in self.x.voc.mentions(Folded("الحال وصف فضلة"))])
        finally:
            self.x.voc.strict = False

    def test_an_example_that_opens_with_fi(self):
        r = self.read("وَيَجِبُ تَقْدِيمُ الْخَبَرِ نَحْوُ فِي الدَّارِ صَاحِبُهَا.")
        self.assertIn("فِي الدَّارِ صَاحِبُهَا", r.examples)

    def test_turkish(self):
        t = TurkishExtractor(self.voc)
        rs = t.extract("MÜBTEDANIN HABER ÜZERİNE TAKADDÜM ETTİĞİ YERLER\n1.   Mübteda ve Haber Maarife olurlarsa.( زيد المنطلق ) gibi.\n", "b", "s")
        self.assertEqual(len(rs), 1)
        r = rs[0]
        self.assertEqual((r.term["id"], r.examples), ("mubtada", ["زيد المنطلق"]))
        self.assertTrue(r.conditions and any(x["id"] == "taqdim" for x in r.rulings))

    def test_a_print_with_its_headings_in_the_text(self):
        """v376-RUL: the edition's headings are the place of a rule, never a rule."""
        page = "=== p. 1 (1) [باب الحال] ===\n[باب الحال]\n[أوصاف الحال] :\nالثاني أن تكون مشتقة\n[الطويل]\nشرح الحال: وصف فضلة\n"
        at = lambda inline: [(p.section, p.text) for p in HeadedShamelaReader(inline).read(page)]
        self.assertEqual(at(False)[-1], ("باب الحال › أوصاف الحال", "الثاني أن تكون مشتقة شرح الحال: وصف فضلة"))
        two = page + "=== p. 2 (2) [باب التمييز] ===\nوهو نكرة\n"
        self.assertEqual([p.section for p in HeadedShamelaReader(False).read(two)][-1], "باب التمييز")      # the chapter ends with the print's running head
        self.assertTrue(HeadedShamelaReader.counts("الباب الاول") and not HeadedShamelaReader.counts("باب الحال"))
        self.assertEqual(at(True)[-1][0], "باب الحال › شرح الحال")
        self.assertIsInstance(reader_for(page), ShamelaReader)
        self.assertNotIsInstance(reader_for(page), HeadedShamelaReader)      # by the feed's word only

    def test_the_term_of_a_chapter(self):
        """In the chapter on the exception a statement that names the badal is still about the exception."""
        look = self.voc.of
        about = lambda h: subjects(h, look(h), look)
        self.assertEqual(about("باب المستثنى")[:1], ["istithna"])
        self.assertEqual(about("باب المعرب والمبني"), [])
        self.assertEqual(about("باب المفعول الذي لم يسم فاعله"), ["naib-fail"])
        x = RuleExtractor(self.voc)
        x.recognisers = by_chapter(x.recognisers, self.voc)
        ar = "وإن كان الكلام غير موجب جاز البدل"
        self.assertEqual(x.statement(ar, section="باب المستثنى").term["id"], "istithna")
        self.assertNotEqual(self.read(ar, section="باب المستثنى").term["id"], "istithna")      # the older order, kept for the books fed before

    def test_the_fed_books_of_v376(self):
        ev = json.loads((ROOT / "research/rule-extractor/evaluation-rul376.json").read_text(encoding="utf-8"))
        for bid in ("mufassal", "mumti", "awdah", "ajurrumiyya", "kafiya_shafiya"):
            led = json.loads((ROOT / f"content/rules/coverage_{bid}.json").read_text(encoding="utf-8"))
            ids = {e["id"] for e in led["entries"]}
            said = next(v for k, v in ev.items() if k.startswith(bid + " "))
            self.assertEqual(said["precision"][1] - said["precision"][0], len(said["not_rules"]))
            self.assertLessEqual(len(set(said["not_rules"]) - ids), 1, bid)
            if bid != "kafiya_shafiya":          # in the tree since v339 with the editor's notes under their own mark; the reader leaves them
                self.assertNotIn("hashiya", (ROOT / books()[bid].feeds[0].path).read_text(encoding="utf-8"))
            asked = led["probes"]["dev"]["asked"] + led["probes"]["held"]["asked"]
            self.assertEqual(asked, led["counts"].get("probes ok", 0) + led["counts"].get("probes fail", 0), bid)
        self.assertNotIn("Lāmiyya", json.loads((ROOT / "content/rules/coverage_lamiyya.json").read_text(encoding="utf-8")).get("built_by", ""))

    def test_the_chapters_of_stage_two(self):
        """v376-RUL: the causes of the wrong terms, one line each (the largest first)."""
        look = self.voc.of
        about = lambda h: subjects(h, look(h), look)
        self.assertEqual(about("المعتل العين واللام")[0], "lafif")
        self.assertEqual(about("نواسخ الابتداء"), ["kana", "inna", "zann"])
        self.assertEqual(about("باب الموصولات")[0], "mawsul")                  # «لات» is a word, not a piece of one
        self.assertEqual(about("باب جمع التكسير › مدخل")[0], about("باب جمع التكسير")[0])
        self.assertEqual(about("الكلام وما يتألف منه › علامات الاسم"), [])      # many subjects: the statement's own words decide

    def test_an_argument_is_no_rule(self):
        x = RuleExtractor(self.voc)
        x.recognisers = [*x.recognisers, Argument()]
        for ar, rule in (("ألا ترى أن الواو لا يجوز حذفها هنا", False), ("وقد تقدم ذكر ما يجوز فيه الحذف", False), ("يلزمه أن لا يجوز حذف الواو", False),
                         ("ولا يجوز تقديم خبر ما دام عليها", True), ("وكل اسم على فعلى لا يكون إلا ممنوعا من الصرف", True)):
            r = x.statement(ar, section="باب")
            self.assertEqual(r.is_rule, rule, ar)
            self.assertTrue(rule or r.why_raw)
            self.assertTrue(self.read(ar, "باب").is_rule, ar)                  # the filter is what sends it back

    def test_a_table_that_names_a_chapter_once(self):
        page = "=== p. 1 (1) [باب الحال] ===\nالحال وصف\n=== p. 2 (2) [مدخل] ===\nوهو فضلة\n=== p. 3 (3) [فصل] ===\nالتمييز نكرة\n"
        self.assertEqual([p.section for p in TabledShamelaReader().read(page)], ["باب الحال", "باب الحال › مدخل", "فصل"])
        self.assertNotIsInstance(reader_for(page), TabledShamelaReader)          # by the feed's word only

    def test_schema_and_recall_floors(self):
        """The floors are the frozen figures (research/rule-extractor/evaluation-frozen.json): an edit of the cues must not lose what was found."""
        froz = json.loads((ROOT / "research/rule-extractor/evaluation-frozen.json").read_text(encoding="utf-8"))["books"]
        for bid, want in froz.items():
            b = books()[bid]
            recs = [r for f in b.feeds for r in self.x.file(f, bid)]
            for r in recs[::40]:
                self.assertEqual(validate(r.as_json(), SCHEMA), [], r.id)
            q = recall(json.loads((ROOT / b.ledger).read_text(encoding="utf-8"))["entries"], recs)
            self.assertEqual(q.entries, want["recall"][1])
            self.assertGreaterEqual(q.found, want["recall"][0], bid)


if __name__ == "__main__":
    unittest.main()
