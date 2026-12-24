"""The span of a formula of praise or prayer inside a sentence (v376-RUL; twin of ``Thana378`` in ``prototype/reader.html``).

«تَعَالَى», «رَحِمَهُ اللَّهُ», «رَضِيَ اللَّهُ عَنْهُ», «عَزَّ وَجَلَّ», «صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ» stand between two parts of one sentence and have no place in it: a
muʿtariḍa (Ibn Hishām, Qawāʿid al-iʿrāb, m.128). The reader reads the other words as if the formula were not written; this
module finds the words that belong to it.
"""

from __future__ import annotations

import json
import re
import sys
import unicodedata

ONE = re.compile(r"^(?:تعالي|تبارك|جل|عز|سبحانه|تقدس)$")
NEXT = re.compile(r"^و?(?:تعالي|جل|عز|تبارك|تقدس)$")
RAHIMA = re.compile(r"^رحم(?:ه|ها|هم|هما)$")
ANHU = re.compile(r"^عن(?:ه|ها|هم|هما)$")
SAY = re.compile("^[وف]?[بلك]?(?:قول(?:ه)?|قال|يقول)$")
SAID = re.compile("^[وف]?[بلك]?(?:قول|قال|يقول)$")
NEW = re.compile("[ء-ي]\u0651?\u064e$")
STOP = re.compile(r"[.:!؟?؛،,]\s*$")


class Thana:
    """Finds the formulas of a sentence, each as its first and last word."""

    @staticmethod
    def bare(word: str) -> str:
        """The letters of a word, with the alif maqṣūra written as yāʾ."""
        text = unicodedata.normalize("NFC", word or "").replace("ٰ", "").replace("ٱ", "ا")
        return re.sub(r"[^ء-ي]", "", text).replace("ى", "ي")

    @staticmethod
    def _end(b: list[str], i: int) -> int:
        def at(k: int) -> str:
            return b[k] if k < len(b) else ""

        word, following = b[i], at(i + 1)
        if RAHIMA.match(word):
            return i + 1 if following == "الله" else -1
        if word == "رضي":
            if following == "الله" and ANHU.match(at(i + 2)):
                return i + 2
            return i + 3 if following == "الله" and at(i + 2) == "تعالي" and ANHU.match(at(i + 3)) else -1
        if word == "صلي":
            if following != "الله":
                return -1
            return next((j for j in range(i + 2, min(len(b), i + 8)) if b[j] == "وسلم"), -1)
        if ONE.match(word):
            if following == "الله":
                return -1
            if word == "جل":
                return i + 1 if re.match(r"^(?:جلاله|وعز|وعلا|ثناوه|ثناؤه)$", following) else -1
            return -1 if word == "عز" and following != "وجل" else i
        return -1

    @classmethod
    def spans(cls, rows: list[dict]) -> list[list[int]]:
        """The [first, last] word of every formula with something before it and something after it."""
        b = [cls.bare(r.get("w", "")) for r in rows]
        stop = [bool(STOP.search((r.get("w") or "") + (r.get("punct") or ""))) for r in rows]
        out, i = [], 1
        while i < len(b) - 1:
            end = -1 if stop[i - 1] else cls._end(b, i)
            if end >= 0 and (SAY.match(b[i - 1]) or b[i - 1] == "الله" and i > 1 and SAID.match(b[i - 2])):
                i = end + 1             # «وَقَوْلُهُ تَعَالَى وَقَضَى رَبُّكَ»: only the formula parts the word of saying from what is said
                continue
            if end >= 0 and b[end + 1:end + 2] == ["لا"] and NEW.search(unicodedata.normalize("NFC", (rows[end + 2] if end + 2 < len(rows) else {}).get("w") or "")):
                i = end + 1             # a new sentence follows («لِلهِ تَعَالَى، لَا صُنْعَ لِلْعَبْدِ»)
                continue
            if end >= 0:
                while end + 1 < len(b) and not stop[end] and NEXT.match(b[end + 1]) and not (end + 2 < len(b) and b[end + 2] == "الله"):
                    end += 1
                if end >= len(b) - 1:
                    break
                out.append([i, end])
                i = end
            i += 1
        return out

    @classmethod
    def compare(cls, path: str) -> tuple[int, int]:
        """(sentences read, sentences whose spans differ from the page's)."""
        seen = wrong = 0
        with open(path, encoding="utf-8") as handle:
            for line in handle:
                record = json.loads(line)
                if "spans" not in record:
                    continue
                seen += 1
                wrong += cls.spans(record["rows"]) != record["spans"]
        return seen, wrong


if __name__ == "__main__":
    print(Thana.compare(sys.argv[1]))
