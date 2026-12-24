"""(v379-BAL) the balāgha course against its stories and the project's own copy of the Qurʾān: tools/likeness_steps.py must find nothing."""
import contextlib, importlib.util, io, pathlib, unittest
P = pathlib.Path(__file__).resolve().parents[2] / "tools/likeness_steps.py"


class LikenessSteps(unittest.TestCase):
    def test_check_is_clean(self):
        s = importlib.util.spec_from_file_location("likeness_steps", P); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
        with contextlib.redirect_stdout(io.StringIO()):
            D, bad, asked = m.check()
        self.assertEqual(bad, []); self.assertGreater(asked, 0); self.assertTrue(any(x.get("quiet") for x in D["steps"]))


if __name__ == "__main__":
    unittest.main()
