"""(v495-MIM) The rules of the green and the red of a written ending. Twin of Zabt492.QAWAID in prototype/reader.html.

    The page takes one ending off, asks its vowelling engine for it and hands what it knows to an ordered list of rules; the first
    that answers wins. This file holds the same list over a plain record of one ending, written by tools/zabt_page495.js:

        w      the word as it was typed            ok      its standing before: 1 right, "" not known
        rule   the engine's rule for it before     said    the case it was typed with: raf, nasb, jarr
        yk, yr the engine's case and rule without the ending ("" = no answer)
        zk     its case with the alif of the tanwin taken off as well
        al     it carries the article              takes   a verb before it may take an object and has none
        raf, nasb, jarr   the word as it would be written in that case, "" where nothing may be blamed (Slip494.may)
        free   the same question without a rule, as three digits

    judge(rec)   (id of the rule, verdict, lowers); verdict: right, open (named as not judged), blame, leave
    could(rec)   may any answer of the engine end in «blame»? Where not, «Cümleme bak» does not ask the engine (its cheap question)
"""
import re
import unicodedata

CASES = ("raf", "nasb", "jarr")
_FATHA = re.compile("\u064E\u0651?ا?$")
_AL = re.compile("^(?:[وف]\u064E)?ال")


class Qaida:
    """One rule: trig = the cue, at = the verdict or None, lowers = it may take back a «right» that stood before, on = its switch."""

    def __init__(self, id, at, trig=None, lowers=False):
        self.id, self.at, self.trig, self.lowers, self.on = id, at, trig, lowers, True

    def read(self, c):
        return self.at(c) if self.on and (self.trig is None or self.trig(c)) else None


QAWAID = [
    Qaida("quality-or-object", lowers=True,
          trig=lambda c: c["yr"] in ("nat", "badal") and c["al"] and c["said"] != "jarr",
          at=lambda c: None if not c["takes"] else "right" if c["said"] == "nasb" else "open"),
    Qaida("less-likely", lowers=True,
          trig=lambda c: c["yk"] and c["yk"] == c["said"],
          at=lambda c: "open" if c["zk"] and c["zk"] != "nasb" else None),
    Qaida("same-case", at=lambda c: "right" if c["yk"] and c["yk"] == c["said"] else None),
    Qaida("khabar-inna",
          trig=lambda c: c["ok"] == 1 and c["rule"] == "innaKhabar",
          at=lambda c: "leave" if c["said"] == "raf" else None),
    Qaida("fatha-for-jarr",
          trig=lambda c: c["yk"] == "jarr" and _FATHA.search(unicodedata.normalize("NFC", c["w"])),
          at=lambda c: None if _AL.search(c["w"]) else "open"),
    Qaida("other-case",
          trig=lambda c: c["yk"] and c["yk"] != c["said"],
          at=lambda c: "blame" if c[c["yk"]] else None),
    Qaida("not-judged", at=lambda c: "leave" if c["ok"] == 1 else "open"),
]


def judge(c, rules=None):
    for q in QAWAID if rules is None else rules:
        v = q.read(c)
        if v:
            return q.id, v, q.lowers
    return "", "leave", False


def could(c):
    free = dict(zip(CASES, (x == "1" for x in c["free"])))
    return any(judge({**c, **free, "yk": k, "yr": "", "zk": "", "takes": 0})[1] == "blame" for k in CASES)


if __name__ == "__main__":
    import json
    import sys
    from collections import Counter
    d = json.load(open(sys.argv[1], encoding="utf-8"))
    R = [dict(zip(d["fields"], c)) for c in d["cases"]]
    bad = [c for c in R if judge(c) != (c["id"], c["v"], bool(c["lowers"])) or int(could(c)) != c["could"] or c["v"] == "blame" and not c["could"]]
    print(len(R), "endings;", len(bad), "differ;", dict(Counter(c["id"] + " " + c["v"] for c in R)))
    sys.exit(1 if bad or not R else 0)
