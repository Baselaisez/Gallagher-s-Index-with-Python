"""``Jumla378``: the answer of a condition, found by what the condition still needs.

Alfiyya 702 (Ibn ʿAqīl 4:32) «فِعْلَيْنِ يَقْتَضِينَ شَرْطٌ قُدِّمَا ... يَتْلُو الْجَزَاءُ وَجَوَابًا وُسِمَا»: the tool asks for two verbs, and the first one behind the
condition's own clause is its answer, passed over while kāna still wants its khabar, a relative or «أَنْ» its verb, a saying its said words.

``python3 -m qissa_core.core_grammar.nahw.rul376.shart DUMP.jsonl`` compares with the page's answers, one ``{id, rows, facts, answers}`` a line."""

from __future__ import annotations

import json
import re
import sys
from typing import Any, Dict, List, Mapping, Optional, Sequence

from ..text import letters, nfc, t

Fact = Mapping[str, Any]
_OUT = re.compile(r"[«»،؛.:!؟\s()]")


def _fold(b: str) -> str:
    return re.sub("[أإآٱ]", "ا", b)


def fact(r: Mapping[str, Any]) -> Dict[str, Any]:
    w = _OUT.sub("", nfc(str(r.get("w") or "")))
    b = _fold(letters(w)).replace("ى", "ي")
    p, k = str(r.get("punct") or ""), str(r.get("kind") or "")
    lem = letters(str(r.get("lemma") or ""))
    l0, b0 = lem[:1], b[:1]
    joined = (t("^[وف]َ", w) and len(b) >= 2
              and (t("^[وف]َا", w) and k.startswith("verb") and l0 == b0 and b[2:3] == b0
                   or _fold(lem)[:1] != b0 or b[1] == b0 and lem[:1] == b[1] and len(lem) < len(b)))
    te = str(r.get("tense") or "")
    m = t("^(mudari|mansub|majzum|majhulMudari|majhulMansub|majhulMajzum)", te) if te else t("^[يتنا][َُ]", w[2:] if joined else w)
    return {"w": w, "b": b, "amr": te.startswith("amr"), "m": m, "c": b[1:] if joined else b, "j": b0 if joined else "", "verb": k.startswith("verb") and not r.get("kindNoun"),
            "noun": k.startswith("noun"), "stop": t("[.؛:!؟]", p), "comma": t("[،,•]", p)}


class Shart:
    NEG = "^(لا|لم|لن|ما|قد|سوف|ليس)$"
    KANA = "^(كان|كانت|كنت|كنتم|كنا|كانوا|كانا|كانتا|يكن|تكن|يكون|تكون|اكن|نكن|يكونوا|تكونوا|يك|تك|اك|نك|ليس)$"
    JAZIM = "^(ان|من|متي|مهما|اينما|حيثما|ايما)$"
    SUB = ("^[وف]?[لبك]?(الذي|التي|الذين|اللذان|اللذين|اللتان|اللتين|اللاتي|اللواتي|لذين|ما|مما|عما|فيما|كما|من|ممن|عمن|ان|انه|انها|انهم|انك|اني|لانه|لانها|لان|كي|حتي|"
           "حيث|اذ|حين|يوم|بعدما|قبلما|ريثما|طالما|مثلما|كانه|كانها|الا|لكن)$")
    SHOWN = "^(نحو|مثل|اي|كقولك|كقوله|كقولهم|كقول|قوله|قولك)$"
    PRE = "^(حتي|ان|انه|انها|انهم|انهما|انك|انكم|اني|انا|انما|لكن|لكنه|لكنها|كان|كانه|كانها|الذي|التي|الذين|من|ما|لانه|لانها|لانهم|بل|اي|نحو|او|ام|ثم|و|ف|لا|الا)$"
    SAY = "^(قال|قالت|قالوا|قلت|قلنا|قيل|يقول|تقول|يقال|يقولون|قل|نادي|اقول|نقول)$"
    HAS = "^(في|علي|من|الي|عن|مع|عند|عندي|عنده|عندك|عندنا|بين|كذلك|هناك|له|لها|لهم|لك|لي|لنا|فيه|فيها|به|بها|عليه|عليها|منه|منها)$"

    def __init__(self, off: Sequence[str] = ()) -> None:
        self.off = frozenset(off)

    def tool(self, F: Sequence[Fact], i: int) -> bool:
        x, n, p = F[i], F[i + 1] if i + 1 < len(F) else None, F[i - 1] if i else None
        u = re.sub("^[وف]َ", "", x["w"])
        if (n is None or x["stop"] or p and not p["stop"] and p["c"] == "ما" and t("^إِنِ?ْ?$", x["w"])
                or t("^(?:لَوْ|إِنْ)$", u) and n["noun"] and t("ًا?$|اً$", n["w"])):
            return False
        opens = p is None or p["stop"] or p["comma"] or bool(x["j"]) or t("^(و|ف|بل|حتي|كان|كانت|انه|انها|انك|اني|انا)$", p["b"])
        if u == "إِذَا":
            return not (n["noun"] and x["j"] == "ف" and not any(y["verb"] for y in F[i + 1:i + 4]))
        if t("^إِنِ?ْ?$", u):
            return n["verb"] or t("^(لم|لا|ما)$", n["b"])
        if t("^لَوْ?ِ?$", u):
            return not (p and t("^(ود|ودت|يود|تود|تمني)$", p["c"]))
        if u == "كُلَّمَا":
            return True
        if u == "لَمَّا":
            return not (n["verb"] and t("^[يتنأا]", n["b"]) and t("ْ$", n["w"]) and not t("تْ$", n["w"]))
        if t("^مَ[نته]", u) and t("^(من|متي|مهما)$", x["c"]):
            return opens and (n["verb"] or t("^(لم|لا)$", n["b"]))
        return t("^(أَيْنَمَا|حَيْثُمَا|أَيَّمَا)$", u)

    @staticmethod
    def ind(x: Fact) -> bool:
        return x["noun"] and t("[ًٌٍ]ّ?[اى]?$", x["w"])

    @staticmethod
    def pray(F: Sequence[Fact], j: int) -> bool:
        c, n = F[j]["c"], F[j + 1] if j + 1 < len(F) else None
        return (t("^(تعالي|تبارك|سبحان)$", c)
                or t("^(صلي|رحم|رحمه|رحمها|رحمهم|رحمهما|رضي|لعن|لعنه|عليه)$", c) and n is not None and n["b"] == "الله"
                or t("^(عز|جل)$", c) and any(y is not F[j] and t("^(عز|جل)$", y["c"]) for y in F[max(0, j - 2):j + 3])
                or c == "سلم" and any(y["c"] == "صلي" for y in F[max(0, j - 6):j]))

    def needs(self, F: Sequence[Fact], s: int, e: int) -> bool:
        """kāna whose khabar has not been read before place ``e``"""
        return t(self.KANA, F[s]["c"]) and not any(
            self.ind(x) and "ً" in x["w"] or x["noun"] and not x["stop"] and t("[^ا]َ(?:ّ)?(?:هُ|هَا|هُمْ)?$|َيْنِ$|ِينَ$", x["w"])
            or t(self.HAS, x["c"]) or t("^[بلك]ِ|^كَ|^لِل", x["w"]) for x in F[s + 1:e])

    def after(self, F: Sequence[Fact], c: int) -> bool:
        """the condition written after what answers it («أَمْضِي إِذَا قَالَ …»)"""
        if c < 1:
            return False
        p = F[c - 1]
        if F[c]["j"] or p["stop"] or p["comma"] or t(self.PRE, p["c"]):
            return False
        for j in range(c - 1, -1, -1):
            x = F[j]
            if j < c - 1 and (x["stop"] or x["comma"]):
                break
            if t(self.PRE, x["c"]) and not t("^(ما|من|لا|او|و|الا)$", x["c"]):
                return False
            if x["verb"] and not self.pray(F, j) and not t(self.KANA, x["c"]):
                return not t(self.SAY, x["c"])
        return False

    def answer(self, F: Sequence[Fact], c: int) -> Optional[Dict[str, Any]]:
        if "after" not in self.off and self.after(F, c):
            return None
        s = -1
        for j in range(c + 1, min(len(F), c + 9)):
            if F[j]["verb"]:
                s = j
                break
            if F[j]["stop"]:
                return None
        if s < 0 or F[s]["stop"]:
            return None
        cands: List[Dict[str, Any]] = []
        past, kana, say = t("^(لما|كلما)$", F[c]["c"]), t(self.KANA, F[s]["c"]), t(self.SAY, F[s]["c"])
        law = t("^(لو|لولا)$", F[c]["c"])

        def mud(k: Mapping[str, Any]) -> bool:
            return F[k["j"]]["m"] and not F[k["j"]]["w"].endswith("ْ") and not t("^(لم|لن)$", F[k["j"] - 1]["c"])

        def past0(k: Mapping[str, Any]) -> bool:
            return t("^(?:قد|ما|لم)$", F[k["lo"]]["c"]) or not F[k["j"]]["m"]

        def owes(k: Mapping[str, Any]) -> bool:
            if k["how"] == "comma":
                return False
            q, v = F[k["lo"] - 1], F[k["j"]]
            if k["lo"] - 1 == s and not kana:
                return False
            if self.needs(F, s, k["lo"]) or self.ind(q):
                return True
            return t("^[يتنا]", v["b"]) and q["noun"] and t("ُّ?$", v["w"]) and not t("^[يتنا]", F[s]["c"])

        sub = said = False
        for j in range(s + 1, len(F)):
            x, p = F[j], F[j - 1]
            if p["stop"] or t(self.SHOWN, x["c"]):
                break
            if x["verb"] and self.pray(F, j):
                continue
            if j > s + 1 and x["j"] == "و" and self.tool(F, j):
                break
            lo = j
            while lo - 1 > s and not F[lo - 1]["stop"] and not F[lo - 1]["comma"] and t(self.NEG, F[lo - 1]["c"]):
                lo -= 1
            h, q = F[lo], F[lo - 1]
            if "v490" not in self.off:
                if x["verb"] and x["amr"] and x["j"] == "ف":   # «فَأَدُّوهَا»: a command never stands as a condition
                    return {"tool": c, "shart": s, "at": j, "lo": j, "how": "fa"}
                if (x["verb"] and (q["verb"] or q["c"] == "عاد") and not q["comma"] and lo == j and not x["j"]
                        and (t("^(?:خال|ظن|حسب|راي|وجد|زعم)(?:ه|ها|هم|ك|ني)$", q["c"]) and x["m"]
                             or lo - 1 != s and (q["j"] or lo > 1 and F[lo - 2]["c"] == "ثم") and not x["m"]
                             and any(y["verb"] and not y["j"] and not y["m"] for y in F[j + 1:]))):
                    continue
            if x["b"] == "فصاعدا":
                continue
            if x["j"] == "ف" and not x["verb"] or x["verb"] and h["j"] == "ف" and lo < j:
                if any(not owes(k) and k["how"] != "faVerb" and not mud(k) for k in cands):
                    break
                return {"tool": c, "shart": s, "at": j, "lo": lo, "how": "fa"}
            if not x["verb"] or t("[^يت]ِ(?:هِ?|هَا|هِمْ?|هِمَا|كَ|كُمْ|نَا)$", x["w"]):
                if self.tool(F, j):
                    sub = True
                elif (t(self.SUB, x["b"]) and not (x["b"] == "الا" and x["w"] != "أَلَّا") and not t("^(?:[وف]َ)?مِن", x["w"])
                      and not (x["b"] == "ما" and j + 1 < len(F) and F[j + 1]["verb"] and p["comma"])):
                    sub = True
                continue
            if (t("^لِ", x["w"]) or kana and lo == s + 1 or past and h["c"] == "قد"
                    or past and t("^[يتنا][ُِّ]?َ?", x["w"]) and t("[ُ]$|ونَ$|انِ$", x["w"])):
                continue
            if x["j"] or h["j"] or t("^(ثم|او|ام|و|ف)$", q["c"]):
                if x["j"] == "ف" and (p["comma"] or x["m"] and not cands and not sub):
                    cands.append({"j": j, "lo": lo, "how": "faVerb"})
                continue
            if law and (t("^لَ", x["w"]) or h["c"] == "ما" and lo < j and not x["m"] and not any(y["verb"] and t("^لَ", y["w"]) for y in F[j + 1:])):
                return {"tool": c, "shart": s, "at": j, "lo": lo, "how": "law"}
            if sub:
                sub = False
                continue
            if say and not q["comma"] and not cands and not said:
                said = True
                continue
            if t("^وَ?اللّ?[َٰ]?هِ$", q["w"]):
                return None
            cands.append({"j": j, "lo": lo, "how": "comma" if q["comma"] or p["comma"] else "bare"})
        if not cands:
            return None
        k = next((x for x in cands if x["how"] != "faVerb" and not owes(x)), None)
        if k and k["how"] == "bare" and mud(k):
            k = next((x for x in cands if x["lo"] > k["lo"] and past0(x) and x["how"] != "faVerb" and not self.ind(F[x["lo"] - 1])), k)
        if not k:
            k = next((x for x in cands if x["how"] == "comma"), None) or next((x for x in cands if x["how"] != "faVerb"), cands[0])
        bare = k["how"] == "bare"
        last = ("last" not in self.off and k["lo"] < k["j"] and t("^(لا|لم)$", F[k["lo"]]["c"]) and len(cands) == 1 and not F[k["lo"]]["j"]
                and not any(y["verb"] for y in F[k["j"] + 1:]))
        if bare and not last and (self.needs(F, s, k["lo"]) or owes(k) and self.ind(F[k["lo"] - 1]) and mud(k)):
            return None
        v, b = F[k["j"]], F[c - 1] if c else None
        if ("v490" not in self.off and k["how"] != "faVerb" and t(self.JAZIM, F[c]["c"]) and v["m"] and not F[s]["m"]
                and t("ُ(?:هُ|هَا|هُمْ|كَ|نِي)?$|ونَ$|انِ$", v["w"]) and not t("ْ(?:هُ|كُمُ?)$", v["w"])
                and (F[c]["c"] == "من" or b and b["noun"] and not b["stop"] and not b["comma"] and not F[c]["j"])):
            return None
        return {"tool": c, "shart": s, "at": k["j"], "lo": k["lo"], "how": "only" if bare and owes(k) else "mud" if bare and mud(k) else k["how"]}

    def answers(self, F: Sequence[Fact]) -> List[Dict[str, Any]]:
        out = []
        for c, x in enumerate(F):
            p = F[c - 1] if c else None
            if x["w"] == "وَإِلَّا" and (p is None or p["stop"] or p["comma"]) and c + 1 < len(F):
                j = c + 1
                while j < len(F) and t(self.NEG, F[j]["c"]):
                    j += 1
                if j < len(F) and F[j]["verb"] and not F[j]["j"]:
                    out.append({"tool": c, "shart": c, "at": j, "lo": c + 1, "how": "illa"})
                continue
            a = self.answer(F, c) if self.tool(F, c) else None
            if a:
                out.append(a)
        return out


def compare(path: str) -> Dict[str, Any]:
    out: Dict[str, Any] = {"sentences": 0, "answers": 0, "differ": 0, "first": []}
    S = Shart()
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            d = json.loads(line)
            F = [fact(r) for r in d["rows"]]
            mine, out["sentences"] = S.answers(F), out["sentences"] + 1
            out["answers"] += len(d["answers"])
            if F != d["facts"] or mine != d["answers"]:
                out["differ"] += 1
                if len(out["first"]) < 5:
                    out["first"].append([d["id"], [[a, b] for a, b in zip(F, d["facts"]) if a != b][:2], mine, d["answers"]])
    return out


if __name__ == "__main__":
    print(json.dumps(compare(sys.argv[1]), ensure_ascii=False))
