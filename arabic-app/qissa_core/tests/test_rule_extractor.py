"""The rule extractor (v373-RULE): the record's parts on short statements, the readers, the probes' filters, the recall floors."""

import json
import unittest
from pathlib import Path

from qissa_core.ingestion_pipeline.schema import validate
from qissa_core.rule_extractor import SCHEMA, RuleExtractor, Vocabulary
from qissa_core.rule_extractor.books import books
from qissa_core.rule_extractor.evaluate import recall
from qissa_core.rule_extractor.probes import ProbeBuilder, is_nisba, is_origin, is_tasgir
from qissa_core.rule_extractor.sources import BracketPageReader, PagedLinesReader, PlainReader, ShamelaReader, reader_for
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

    def test_turkish(self):
        t = TurkishExtractor(self.voc)
        rs = t.extract("MÜBTEDANIN HABER ÜZERİNE TAKADDÜM ETTİĞİ YERLER\n1.   Mübteda ve Haber Maarife olurlarsa.( زيد المنطلق ) gibi.\n", "b", "s")
        self.assertEqual(len(rs), 1)
        r = rs[0]
        self.assertEqual((r.term["id"], r.examples), ("mubtada", ["زيد المنطلق"]))
        self.assertTrue(r.conditions and any(x["id"] == "taqdim" for x in r.rulings))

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
