# -*- coding: utf-8 -*-
"""(v380-DIR) unit tests of the corrections of the review of 23 Dec 2026 in the data and export tools; no torch, no page, no text of an
owner's row (made-up words only). Run: python3 -m unittest discover -s tools/ml/tests"""
import collections, pathlib, sys, unittest

ROOT = pathlib.Path(__file__).resolve().parents[3]
for d in ("tools/ml", "tools"): sys.path.insert(0, str(ROOT / d))
import ft_data as D       # noqa: E402
import owner_sentences_sheet as SH   # noqa: E402


class OwnerCase(unittest.TestCase):
    def test_built_with_no_seat_is_taught_as_built(self):
        g = collections.Counter()
        self.assertEqual(D.owner_case("mabni:-", "owner", g), "mabni"); self.assertEqual(sum(g.values()), 1)
        self.assertEqual([D.owner_case(v, "owner", g) for v in ("marfu", "mabni:marfu", "", None)], ["marfu", "mabni:marfu", None, None]); self.assertEqual(sum(g.values()), 1)
        self.assertTrue(set(D.OWNER_CASE.values()) <= set(D.CASES))
        self.assertFalse(SH.same_case("mabni:marfu", "mabni:-"))   # the gold's own code stays strict: it must not be rewritten to «mabni»


if __name__ == "__main__": unittest.main()
