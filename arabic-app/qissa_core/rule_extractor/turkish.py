"""The Turkish sources (v373-RULE): lesson digests in modern Turkish that keep the Arabic terms — «Fail fiile muttasıl zamir olursa. (نصرت زيدا) gibi».

Only what these digests write plainly: a line is a statement, a numbered or dotted line is read under its heading (the heading holds the
ruling, the line its condition), and the example is the Arabic between brackets before «gibi». Ottoman script is not read here: such a
file's Arabic is read by the Arabic extractor, its Ottoman prose stays raw.
"""

from __future__ import annotations

import re
from typing import Dict, List, Optional, Tuple

from .extractor import Feed, RuleExtractor
from .record import RuleRecord
from .sources import HEADING, Reader
from .statements import clean

_TR = str.maketrans("ıİIâîûêÂÎÛşçğöüŞÇĞÖÜ’‘´`", "iiiaiueaiuscgouscgou''''")
AR = re.compile("[ء-ي]")
AR_RUN = re.compile(r"[ء-يٱ\u064b-\u0652][ء-يٱ\u064b-\u0652 ]*[ء-ي\u064b-\u0652]")


def fold(s: str) -> str:
    """Lower case, the diacritics off, the apostrophes out."""
    return re.sub(r"\s+", " ", s.translate(_TR).lower().replace("'", "")).strip()


#: the terms of the digests → the concepts of rule_vocab.json, the longer first
TERMS: List[Tuple[str, str]] = [(p, c) for p, c in (
    (r"naib-?i? ?fail", "naib-fail"), (r"mef ?ul[uü]?n? ?mutla[kg]", "maful-mutlaq"), (r"mef ?ulu? (?:leh|lieclihi)", "maful-lah"), (r"mef ?ulu? fih|zarf", "maful-fih"), (r"mef ?ulu? maah", "maful-maah"),
    (r"mef ?ul|m\.bih", "maful-bih"), (r"mubteda", "mubtada"), (r"haber", "khabar"), (r"gayri? munsarif", "mamnu"), (r"munsarif", "mamnu"), (r"tenazu", "tanazu"), (r"munada|nida|terhim|nudbe", "nida"),
    (r"istisna|mustesna", "istithna"), (r"\bhal\b|halin\b", "hal"), (r"temyiz", "tamyiz"), (r"izafet|muzaf", "idafa"), (r"sifat|na.?t\b", "naat"), (r"te.?kid|tekit", "tawkid"), (r"\bbedel", "badal"), (r"\batf|matuf", "atf"),
    (r"harfi? cer|mecrur", "jarr"), (r"kasem", "qasam"), (r"ism-?i fail", "ism-fail"), (r"ism-?i mef.?ul", "ism-maful"), (r"mastar|masdar", "masdar"), (r"fail", "fail"), (r"zamir", "mudmar"), (r"mevsul|sila", "mawsul"),
    (r"tesniye", "muthanna"), (r"cemi? ?m[uü]?zekker", "jam-salim"), (r"cemi? ?m[uü]?ennes", "jam-salim"), (r"cemi? ?mukesser", "taksir"), (r"esma-?i sitte", "five-nouns"), (r"muzari", "mudari"), (r"\bmazi", "madi"), (r"\bemir|\bemr", "amr"),
    (r"idgam", "idgham"), (r"i.?lal|kalb", "ilal"), (r"ecvef", "ajwaf"), (r"nakis", "naqis"), (r"misal-?i? (?:vavi|yai)", "mithal"), (r"hemze", "hamza"), (r"aded|sayi", "adad"), (r"cumle", "jumla"), (r"i.?rab|mureb", "irab"), (r"mebni", "bina"), (r"\bamil", "amil"))]
RULING: List[Tuple[str, str]] = [
    (r"vacip|vucub|lazim(?:dir| gelir)|gerekir|sarttir", "wajib"), (r"caiz (?:degil|olma)", "!jaiz"), (r"caiz|cevaz", "jaiz"), (r"mumteni|olamaz|yapilamaz|mani olur", "mumtani"),
    (r"merfu|\bref|raf", "raf"), (r"mensu[bp]|\bnas[bp]", "nasb"), (r"mecrur|\bcerr?i?\b", "jarr"), (r"meczum|\bcezm", "jazm"), (r"mebni", "bina"), (r"mu.?reb", "irab"), (r"hazf|duser|dusurul", "hadhf"),
    (r"kalb|cevril|donus", "qalb"), (r"idgam", "idgham"), (r"nakl", "naql"), (r"takaddum|one gec|mukaddem|tehir|te.?hir", "taqdim"), (r"amel e(?:d|t)", "amal"), (r"dahil ol|duhul|bitis|muttasil", "dukhul"),
    (r"yapil|getiril|uzere", "form"), (r"sartlari|sarti", "need"), (r"\bol(?:ur|arak|malidir|mayacak|acak)", "sense"), (r"iledir|iledi", "sense")]
COND = re.compile(r"(?:^|[ ,.])([^,.;]*?(?:olursa|olurlarsa|\w+(?:irsa|arsa|erse|ursa|mazsa|mezse)|oldugu (?:zaman|yerde|durumda)|\w+(?:digi|dugu|tigi|tugu) (?:zaman|yerde)|sartiyla|sarti ?ile|eger [^,.;]*))(?=[ ,.;]|$)")
EXC = re.compile(r"haric|mustesna|disinda|\bancak\b|gayrisinde|\bbaska\b")
SCHOOL = re.compile(r"\w+[ey]? gore|basra|kufe|sibeveyh|ahfes|ihtilaf|ittifak")
DEFN = re.compile(r"ne demektir|demektir|\bdenir|\bdenilir|\bdiye ad|(?:kelime|isim|fiil|harf|lafiz|seyler?|mastar)(?:ler|lar)?(?:dir|dur)\b")
COUNT = re.compile(r"(?:\bbir|iki|uc|dort|bes|alti|yedi|sekiz|dokuz|on|\d+)(?:e|ye)? (?:cesit|kisim|yer|sart|nevi|turlu|tane|ayrilir|kisma|sey|adet)|kac (?:cesit|yer)|nevileri|kisimlari|cesitleri|illetleri|sartlari|sebep|sebeb|yerler\b")
ITEM = re.compile(r"^\s*(?:\d+\s*[.\-)]+|[•*\-–]|\([a-zçğıöşü]\)\s*-?)\s*")


class TurkishExtractor(RuleExtractor):
    lang = "tr"

    def statement_tr(self, text: str, head: Optional[str], item: bool, **kw) -> RuleRecord:
        r = RuleRecord(ar=clean(text), section=head, lang="tr", **kw)
        f, h = fold(re.sub(AR_RUN, " ", text)), fold(head or "")
        own = [c for p, c in TERMS if re.search(p, f)]
        of = [c for p, c in TERMS if re.search(p, h)]
        for m in AR_RUN.finditer(text):
            x = m.group(0).strip()
            if len(x.split()) >= 2 or "gibi" in f:
                r.examples.append(x)
        def rul(s: str) -> List[Dict[str, object]]:
            out: List[Dict[str, object]] = []
            for p, i in RULING:
                m = re.search(p, s)
                if m and not any(z["id"] == i.strip("!") for z in out):
                    out.append({"id": i.strip("!"), "w": m.group(0), **({"neg": True} if i[0] == "!" else {})})
            return out
        r.rulings = rul(f)
        under = item and bool(rul(h))
        if under:
            r.rulings += [z for z in rul(h) if z["id"] not in {y["id"] for y in r.rulings}]      # the heading rules, the line conditions
        r.conditions = [m.group(1).strip() for m in COND.finditer(f)][:3]
        if EXC.search(f):
            r.exceptions = [EXC.search(f).group(0)]   # type: ignore[union-attr]
        if SCHOOL.search(f):
            r.schools = [SCHOOL.search(f).group(0)]   # type: ignore[union-attr]
        t = (of if item and of else own or of)
        if t:
            r.term = {"id": t[0], "ar": head if t is of else clean(text)[:60], "via": "section" if t is of else "subject"}
            r.topics = list(dict.fromkeys(t + own))
            r.science = self.voc.concepts[t[0]].sci if t[0] in self.voc.concepts else None
        strong = [z for z in r.rulings if z["id"] not in ("sense", "form", "dukhul")]
        k = []
        if DEFN.search(f) and (own or of):
            k.append("definition")
        if COUNT.search(f) or item and COUNT.search(h):
            k.append("list")
        if r.schools and r.rulings:
            k.append("disagreement")
        if r.exceptions and r.rulings:
            k.append("exception")
        if r.conditions and (r.rulings or of):
            k.append("condition")
        if strong or r.rulings and (r.conditions or r.examples):
            k.append("ruling")
        if not t:
            r.why_raw = "no term of grammar was read"
        elif not k:
            r.why_raw = "no ruling, definition, count or condition was read"
        elif len(f.split()) + len(r.examples) < 2:
            r.why_raw = "too short to be a statement"
        else:
            r.kinds, r.kind = k, k[0]
        return r

    def extract(self, text: str, book: str, source: str, feed: Optional[Feed] = None, reader: Optional[Reader] = None) -> List[RuleRecord]:
        out: List[RuleRecord] = []
        head: Optional[str] = None
        for i, line in enumerate(text.split("\n"), 1):
            s = line.strip()
            if not s or feed and (feed.first and i < feed.first or feed.last and i > feed.last) or s.startswith(("#", "===")):
                continue
            item = bool(ITEM.match(s))
            lat = [c for c in s if c.isalpha() and not AR.match(c)]
            if not item and lat and sum(1 for c in lat if c.isupper()) > 0.7 * len(lat):
                head = s
                continue
            body = ITEM.sub("", s)
            if out and AR.search(s) and not item and s[:1] in "(（‘" and out[-1].line >= i - 2:
                prev = out[-1]                                                     # an example set on the line below its statement
                out[-1] = self.statement_tr(prev.ar + " " + s, prev.section, True, id=prev.id, book=book, source=source, line=prev.line, page=None)
                continue
            if len(body.split()) < 2:
                continue
            out.append(self.statement_tr(body, head, item, id="%s:%d" % (book, i), book=book, source=source, line=i, page=None))
        return out


__all__ = ["HEADING", "TurkishExtractor", "fold"]
