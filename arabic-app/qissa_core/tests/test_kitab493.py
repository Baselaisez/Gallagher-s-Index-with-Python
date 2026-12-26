"""(v493-KIT) tools/kitab493.py: a page under 90 % is refused, a word without its meaning too, and the steps prepare the story they tell best."""
import copy, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import kitab493 as K  # noqa: E402

BOOK = json.loads((ROOT / "content/kitab493.json").read_text(encoding="utf-8"))
STEPS = json.loads((ROOT / "content/first_steps.json").read_text(encoding="utf-8"))


def bad(change=None, steps=None):
    b, d = copy.deepcopy(BOOK), copy.deepcopy(STEPS)
    if change: change(b)
    if steps: steps(d)
    return " | ".join(K.check(b, d)[2])


def test_the_book_passes_and_the_first_story_reaches_the_aim():
    B, D, no, rows = K.check()
    assert no == [] and len(rows) == 9 and min(r[4] for r in rows) >= K.NEED == 90
    first = K.ranking(D, B)[0]
    assert first[0] == D["steps"][0]["end"]["st"] and first[2]["all"] >= K.AIM == 80


def test_a_page_under_ninety_is_refused():
    out = bad(lambda b: b["pages"][0]["lines"].append({"ar": "خَافَ أَسَدٌ ضَعِيفٌ.", "en": "x", "tr": "x"}))
    assert "page 1: 80.0 % of its running words are known, 90 is the least" in out


def test_a_word_without_a_meaning_or_with_a_wrong_ending_is_refused():
    assert "has no meaning" in bad(lambda b: b["pages"][1]["lines"].append({"ar": "طَارَ.", "en": "x", "tr": "x"}))
    assert "is no form of" in bad(lambda b: b["forms"].update({"أَسَدَا": ["asad", "x", "x"]}))


def test_something_written_onto_a_word_before_a_step_shows_it_is_refused():
    def early(b): b["pages"][0]["lines"][3]["ar"] = "بَابِي؟ بَابٌ كَبِيرٌ؟"
    assert "written onto it that no step showed yet" in bad(early)


def test_a_step_that_loses_its_word_is_seen():
    assert "are known" in bad(steps=lambda d: [s["pool"].update({k: ["asad" if w == "faar" else w for w in v] for k, v in s["pool"].items()}) or s["end"].update(s.get("end0", {})) for s in d["steps"]])
