"""(v491-DRS) tools/first_steps.py: nine ends tell one story, and the checker says so when they do not."""
import copy, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import first_steps  # noqa: E402

DATA = json.loads((ROOT / "content/first_steps.json").read_text(encoding="utf-8"))


def bad(change):
    d = copy.deepcopy(DATA); change(d); return first_steps.check(d)[1]


def test_the_file_passes():
    assert first_steps.check()[1] == []


def test_two_stories_are_refused():
    # a span that is letter for letter right in its own story, so only the one-story rule can catch it
    e = dict(DATA["steps"][3]["end"], st="al-ghurab-wa-jaruh", ch=1, sen="s4", ar="فَطَارَ الْعُصْفُورُ", **{"from": 0, "to": 1})
    out = bad(lambda d: (d["steps"][3].update(end=e), d["steps"][3].pop("end0", None)))   # (v493-KIT) the older closing line rides in end0
    assert len(out) == 1 and "2 stories" in out[0]


def test_tell_and_hook_are_needed_in_both_languages():
    assert bad(lambda d: d["steps"][0]["end"].pop("hook"))
    assert bad(lambda d: d["steps"][8]["end"]["tell"].pop("en"))


def test_a_written_word_was_shown_and_is_one_word():
    assert bad(lambda d: d["steps"][0]["items"].insert(0, {"k": "wr", "w": "$a1"}))
    assert bad(lambda d: d["steps"][8]["items"].append({"k": "wr", "f": "an.vs"}))
    assert sum(i["k"] == "wr" for s in DATA["steps"] for i in s["items"]) == 3
