"""Search by meaning across the three main books, whatever language the question is in.

Two signals are added: shared concepts (a small Arabic/Turkish/English lexicon, so that "circular
causes", "devir" and «الدور» are one thing) and shared letter sequences (character n-grams, which
tolerate inflection and spelling). Every result names the concepts that brought it up.
"""

from __future__ import annotations

import json
import math
import re
import unicodedata
from functools import lru_cache
from typing import Any

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

from .analytics import DEFAULT_DATA_DIR
from .corpus import (
    _CANONICAL_TAHRIR_REFS, _SAHAIF_SECTIONS, _TAHDHIB_SECTIONS, DEFAULT_CITATIONS_PATH, DEFAULT_JUMAL_TEXT_PATH,
    SOURCE_STATUS, SourceCorpus, clean_gelenbevi, discover_source_pdfs, fitz,
)
from .umur_amme import QUESTIONS, quotes

MAIN_BOOKS = ("tahdhib", "tahrir", "gelenbevi")
BOOKS: dict[str, str] = {
    "tahdhib": "Tehzîbü'l-Mantık ve'l-Kelâm — Teftâzânî (تهذيب المنطق والكلام)",
    "tahrir": "Tahrîrü'l-Kavâidi'l-Mantıkıyye — Kutbüddîn er-Râzî (تحرير القواعد المنطقية)",
    "gelenbevi": "Burhân-ı Gelenbevî, tercüme ve şerh (برهان الكلنبوي)",
    "jumal": "el-Cümel — Hûnecî (الجمل)",
    "sahaif": "es-Sahâifü'l-İlâhiyye — Semerkandî (الصحائف الإلهية)",
    "razi_maalim": "Me‘âlimü usûli'd-dîn — Fahreddin er-Râzî (معالم أصول الدين)",
    "amidi_ghaya": "Ğāyetü'l-merâm — Âmidî (غاية المرام)",
    "ghazali_tahafut": "Tehâfütü'l-felâsife — Gazzâlî (تهافت الفلاسفة)",
    "baqillani_tamhid": "Temhîdü'l-evâil — Bâkıllânî (تمهيد الأوائل)",
    "risaleler": "Mantık Risâleleri — Cürcânî, Mehmed Hâlis",
}
LOCAL_INDEX_PATH = DEFAULT_DATA_DIR / "local_passages.json"  # built from your own PDFs; never published

# concept: (Turkish, Arabic, English). Matched as word beginnings, after normalisation.
CONCEPTS: dict[str, tuple[str, str, str]] = {
    "daruriyya": ("zaruriyye|zaruret|zaruri|zorunlu", "الضروري|ضروره|بالضروره|الضرورات", "necessary|necessity|daruriyya"),
    "daima": ("daime|devam|daimi|surekli|daima", "الدائم|دوام|دائم|الدوام", "perpetual|always|permanent|daima"),
    "mashruta": ("mesruta", "المشروط|مشروطه", "conditional necessity|mashruta|as long as described"),
    "urfiyya": ("orfiyye", "العرفي|عرفيه|العامتان|العامتين", "conventional|urfiyya"),
    "wasf": ("vasf|vasif|madame l vasf|vasfiyye", "الوصف|وصفي|الوصفيات|بالوصف", "description|descriptional|wasf"),
    "waqtiyya": ("vaktiyye|vakt", "الوقتي|وقت|بحسب وقت", "temporal|at a time|definite time|waqtiyya"),
    "muntashira": ("muntesire", "المنتشره", "indefinite time|some time|muntashira"),
    "mutlaqa": ("mutlaka|fiilen|bilfiil|ıtlak|itlak", "المطلقه|بالفعل|الاطلاق|الفعليه|فعليه", "actual|actuality|absolute|mutlaqa"),
    "imkan": ("mumkin|mumkine|imkan", "الممكن|ممكن|امكان|الامكان|الممكنتان", "possible|possibility|contingent|contingency|imkan"),
    "la_dawam": ("la devam|la daime|devamsiz", "لا دوام|اللادوام|لا دائم|اللادائمه|الا دوام|لادوام", "non perpetual|not always|not perpetual"),
    "la_darura": ("la zaruret|la zaruriyye", "لا ضروره|اللاضروره|لا ضروريه|الا ضروره", "non necessary|not necessary"),
    "muwajjahat": ("muveccehat|muveccehe|cihet|modal", "الموجهات|الموجهه|الجهه|جهه|بالجهه", "modal|modality|modalities|mode"),
    "basita": ("basita|besait|basit", "البسائط|بسيط|البسيطه", "simple"),
    "murakkaba": ("murekkeb|murekkebat|birlesik", "المركبات|مركب|المركبه|تركيب", "compound|composite|composition"),
    "tanaqud": ("tenakuz|nakiz|celisik|celiski", "التناقض|نقيض|النقيض", "contradiction|contradictory|contradictories"),
    "aks": ("aks|mun akis|munakis|dondurme|evirme", "العكس|تنعكس|انعكست|انعكاس|عكس", "conversion|convert|converse|converts"),
    "aks_naqid": ("aks i nakiz|ters evirme", "عكس النقيض", "contraposition|contrapositive|contrapose"),
    "qiyas": ("kiyas|akise", "القياس|قياس|اقيسه", "syllogism|syllogistic|qiyas"),
    "shakl": ("sekl|sekil|eskal", "الشكل|الاشكال|النظم الكامل", "figure|figures"),
    "shakl1": ("sekl i evvel|birinci sekil|sekl 1", "الشكل الاول|النظم الكامل", "first figure|figure 1|figure one"),
    "shakl2": ("sekl i sani|ikinci sekil|sekl 2", "الشكل الثاني", "second figure|figure 2|figure two"),
    "shakl3": ("sekl i salis|ucuncu sekil|sekl 3", "الشكل الثالث", "third figure|figure 3|figure three"),
    "shakl4": ("sekl i rabi|dorduncu sekil|sekl 4", "الشكل الرابع", "fourth figure|figure 4|figure four"),
    "mukhtalitat": ("muhtelitat|ihtilat|karisim", "المختلطات|الاختلاطات|اختلاط", "mixed|mixture|mixtures|mixed premises"),
    "sughra": ("sugra|kucuk oncul", "الصغري|صغري", "minor premise|minor"),
    "kubra": ("kubra|buyuk oncul", "الكبري|كبري", "major premise|major"),
    "natija": ("netice|sonuc|intac|muntic", "النتيجه|ينتج|الانتاج|انتجت|منتج", "conclusion|productive|yields|follows"),
    "awsat": ("hadd i evsat|orta terim|evsat", "الاوسط|الحد الاوسط", "middle term|middle"),
    "sharti": ("sartiyye|sartiyyat|muttasila|munfasila", "الشرطي|شرطيه|المتصله|المنفصله|متصله|منفصله", "conditional proposition|hypothetical|disjunctive|disjunction|implication"),
    "istithna": ("istisnai|istisna", "الاستثنائي|استثنائي", "exceptive|modus ponens|modus tollens|istithnai"),
    "khulf": ("hulf", "الخلف", "reductio|absurdum|indirect proof"),
    "istiqra": ("istikra|tumevarim", "الاستقراء|استقراء", "induction|inductive"),
    "tamthil": ("temsil|benzetme|analoji|deveran", "التمثيل|الدوران", "analogy|analogical"),
    "burhan": ("burhan|yakiniyyat|yakini", "البرهان|البرهاني|اليقينيات|برهان", "demonstration|demonstrative|proof|certain"),
    "limmi": ("limmi|inni|nicin", "لمي|اني|اللمي|لمّي", "causal demonstration|why and that|that and why|propter quid|quia"),
    "sinaat": ("sinaat|sanayi i hams|cedel|hatabe", "الصناعات الخمس|الجدل|الخطابه|الجدلي", "five arts|dialectic|rhetoric|poetics"),
    "mughalata": ("mugalata|safsata", "المغالطه|السفسطي|سفسطه", "fallacy|sophistry|fallacies"),
    "kulliyat": ("kulliyyat|kulli|cins|fasl|nev|hassa|araz i amm", "الكليات|الكلي|الجنس|الفصل|النوع|الخاصه|العرض العام", "universal|universals|genus|differentia|species"),
    "tarif": ("tarif|kavl i sarih|hadd|resm|tanim", "التعريف|القول الشارح|المعرف|الحد التام|حد تام|رسم", "definition|define|description"),
    "nisab": ("nisbet|umum ve husus|tesavi|tebayun", "النسب|التساوي|التباين|العموم والخصوص", "extension|coextensive|relations between concepts|subset"),
    "dalala": ("delalet|mutabakat|tazammun|iltizam", "الدلاله|دلاله|مطابقه|تضمن|التزام", "signification|meaning of words|reference|denotation"),
    "madula": ("ma dule|madule|udul", "المعدوله|العدول|معدول", "metathetic|negated predicate|infinite term"),
    "mawdu_wujud": ("mevzuun vucudu|bos mevzu|mevzuun varligi", "وجود الموضوع", "existential import|empty subject|subject exists|existence of the subject"),
    "wujud": ("vucud|varlik|mevcud", "الوجود|وجود|الموجود|موجود", "existence|being|exist|exists|existent"),
    "mahiyya": ("mahiyet", "الماهيه|ماهيه|الماهيات", "quiddity|essence|essences|whatness"),
    "madum": ("ma dum|madum|yokluk|adem", "المعدوم|معدوم|العدم|المعدومات", "nonexistent|non existent|nothing|nonexistence|nothingness"),
    "shay": ("sey mi|seydir|seyiyyet", "ليس بشيء|شيييه", "a thing|thinghood"),
    "wujud_dhihni": ("vucud i zihni|zihni varlik|zihin", "الوجود الذهني|الذهني|الذهن|الاذهان", "mental existence|in the mind|intentional|mental"),
    "hal": ("hal vasita|ahval|haller", "الحال|الاحوال|واسطه", "neither existent nor|modes theory|states hal"),
    "ziyada": ("zaid|ziyade|ayn", "زايد|زائد|زياده|زيادته", "additional|added|over and above|distinct from"),
    "ishtirak": ("istirak|musterek|ortak", "مشترك|اشتراك|اشتراكه", "univocal|univocity|shared|equivocal|common"),
    "wajib": ("vacib|vucub", "الواجب|واجب|الوجوب|وجوب", "necessary being|necessary by itself|god|wajib"),
    "tarjih": ("tercih|mureccih|tereccuh|yeter sebep|iki esit", "الترجيح|مرجح|يترجح|ترجيح|ترجح|المتساوي|المتساويين", "sufficient reason|preponderance|preponderator|tip the balance|choice|equal options"),
    "illa": ("illet|sebep|sebeb|muessir|ma lul|nedeni|neden olur", "العله|عله|المعلول|المؤثر|مؤثر|علل", "cause|causes|causality|causation|effect"),
    "dawr": ("devir|devr|dongu|kisir dongu|birbirinin", "الدور|دور", "circle|circular|circularity|cause each other"),
    "tasalsul": ("teselsul|sonsuz|tatbik", "التسلسل|تسلسل|غير النهايه|لا يتناهي|اللانهايه|التطبيق", "regress|infinite|endless|infinity|without end"),
    "huduth": ("hudus|hadis|yaratil|baslangic", "الحدوث|حادث|الحوادث|محدث|محدثه|حدوث", "originated|origination|began|begin|beginning|created|creation"),
    "qidam": ("kidem|kadim|ezel", "القدم|قديم|ازلي|الازل", "eternal|eternity|beginningless"),
    "alam": ("alem|evren|cisim|ecsam", "العالم|عالم|الاجسام|الجسم|جسم", "world|universe|body|bodies|cosmos"),
    "wahda": ("vahdet|birlik|kesret|ittihad|bir olabilir|bir olur|birden cok", "الوحده|الكثره|الاتحاد|اتحد|الواحد|وحده", "unity|oneness|multiplicity|become one|the one"),
    "taqabul": ("tekabul|tezad|tezayuf|meleke", "التقابل|التضاد|التضايف|الملكه|تضاد", "opposition|contrary|contraries|privation|correlatives"),
    "sifat": ("sifat", "الصفات|صفه|صفات", "attribute|attributes"),
    "jawhar": ("cevher|cuz i la yetecezza|atom", "الجوهر|الجزء الذي لا يتجزا|جوهر", "atom|substance|indivisible|atomism"),
    "ikhtiyar": ("ihtiyar|kesb|irade|ozgur", "المختار|الكسب|الاراده|افعال العباد|اختيار", "free will|voluntary|agent|kasb|acquisition"),
    "nazar": ("nazar|marifet|akil yurutme|dusunme", "النظر|المعرفه|نظر", "inquiry|reasoning|obligation to reason|knowledge of god"),
    "ilm": ("ilm|bilgi|tasavvur|tasdik", "العلم|تصور|تصديق|علم الله", "knowledge|know|knows|conception|assent|judgement"),
    "juziyyat": ("cuziyyat|tikel", "الجزييات|بالجزييات", "particulars|particular things"),
    "iman": ("iman|inanc", "الايمان|ايمان|الاذعان", "belief|faith"),
    "maad": ("mead|hasr|dirilis|ahiret|iade", "المعاد|اعاده|الحشر", "resurrection|afterlife|restoration"),
    "husn": ("husn|kubh|iyi ve kotu|iyilik|kotuluk", "الحسن|القبح|الحسن والقبح", "good and evil|good|evil|moral"),
    "taklif": ("teklif|yukumluluk", "التكليف|تكليف", "obligation|obliged|duty|ought"),
    "ruya": ("ruyet|gorme|gorulmesi", "رويه|الرويه", "vision of god|seeing god|seen"),
    "nafs": ("nefs|ruh", "النفس|الروح|الروحانيه", "soul|spirit|self"),
    "haraka": ("hareket|sukun|zaman", "الحركه|حركه|السكون|الزمان", "motion|rest|movement|time"),
    "fard": ("iftiraz|farz", "الافتراض|بفرض|الفرض", "ecthesis|exposition"),
}


def norm(text: str) -> str:
    t = unicodedata.normalize("NFKD", text.replace("ı", "i").replace("\u00ad", ""))
    t = "".join(c for c in t if not unicodedata.combining(c)).lower().replace("ـ", "")
    t = t.replace("ى", "ي").replace("ة", "ه").replace("ı", "i")
    t = re.sub(r"[ʿʾ‘’'ʼ`´]", "", t)
    return re.sub(r"[^\w]+", " ", t).strip()


def _compile(terms: tuple[str, str, str]) -> re.Pattern[str]:
    tr, ar, en = terms
    latin = "|".join(sorted((re.escape(norm(x)) for x in (tr + "|" + en).split("|")), key=len, reverse=True))
    arabic = "|".join(sorted((re.escape(re.sub(r"^ال", "", norm(x))) for x in ar.split("|")), key=len, reverse=True))
    return re.compile(rf"(?<!\w)(?:(?:{latin})|[وفبكل]?(?:ال|لل)?(?:{arabic}))")


@lru_cache(maxsize=1)
def _patterns() -> dict[str, re.Pattern[str]]:
    return {k: _compile(v) for k, v in CONCEPTS.items()}


_PAGE_HEADER = re.compile(r"(?:(?:BİRİNCİ|İKİNCİ) CİLT\s*)?…?-? ?Burhân-ı Gelenbevî Tercüme ve Şerhi")


def concepts_in(text: str) -> dict[str, int]:
    n = norm(_PAGE_HEADER.sub(" ", text))
    out = {k: len(p.findall(n)) for k, p in _patterns().items()}
    return {k: c for k, c in out.items() if c}


def build_local_index() -> int:
    """Read the text layer of your own PDFs page by page. Image-only scans yield nothing."""
    if fitz is None:
        raise RuntimeError("PyMuPDF is required to read PDFs.")
    rows = []
    for key, book in (("gelenbevi", "gelenbevi"), ("mantik_risaleleri", "risaleler"), ("tahrir", "tahrir"), ("taftazani_tahdhib", "tahdhib")):
        path = discover_source_pdfs().get(key)
        if path is None:
            continue
        with fitz.open(str(path)) as doc:
            for i, page in enumerate(doc, 1):
                text = re.sub(r"\s+", " ", re.sub(r"\u00ad\s*", "", page.get_text("text") or "")).strip()
                if book == "gelenbevi":
                    text = clean_gelenbevi(text)
                for start in range(0, len(text), 900):
                    chunk = text[start:start + 1000]
                    if len(chunk) > 120:
                        rows.append({"book": book, "page": i, "title": "", "text": chunk, "status": "quoted"})
    if not rows:
        return 0
    LOCAL_INDEX_PATH.write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")
    index.cache_clear()
    return len(rows)


def _passages() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for page, title, body in _TAHDHIB_SECTIONS:
        rows.append({"book": "tahdhib", "page": page, "title": title, "text": body.split(" — ")[0], "extra": body, "status": "catalogue"})
    for topic, (title, body) in _CANONICAL_TAHRIR_REFS.items():
        rows.append({"book": "tahrir", "page": 0, "title": title, "text": body, "extra": topic, "status": "paraphrase"})
    for page, title, body in _SAHAIF_SECTIONS:
        rows.append({"book": "sahaif", "page": page, "title": title, "text": body.split(" — ")[0], "extra": body, "status": "catalogue"})
    local = json.loads(LOCAL_INDEX_PATH.read_text(encoding="utf-8")) if LOCAL_INDEX_PATH.exists() else []
    rows += local
    if not any(r["book"] == "gelenbevi" for r in local):
        merged: dict[int, dict[str, Any]] = {}
        corpus = SourceCorpus(DEFAULT_CITATIONS_PATH)
        for topic in corpus.all_topics():
            for c in corpus.get_citations(topic):
                if c.book_id == "gelenbevi" and c.page >= 38:  # earlier pages are the editor's introduction
                    row = merged.setdefault(c.page, {"book": "gelenbevi", "page": c.page, "title": "", "text": clean_gelenbevi(c.excerpt), "extra": "", "status": "quoted"})
                    row["extra"] += " " + topic.replace("_", " ")
        rows += merged.values()
    if DEFAULT_JUMAL_TEXT_PATH.exists():
        page = 0
        for line in DEFAULT_JUMAL_TEXT_PATH.read_text(encoding="utf-8").splitlines():
            if m := re.match(r"=== PAGE (\d+) ===", line):
                page = int(m[1])
            elif len(line) > 60:
                rows.append({"book": "jumal", "page": page, "title": "", "text": line.strip(), "status": "quoted"})
    for q in quotes().values():
        rows.append({"book": q["book_id"], "page": q["page"], "title": "", "text": q["text"], "tr": q["tr"], "en": q["en"],
                     "url": q["url"], "extra": q["tr"] + " " + q["en"], "status": "quoted"})
    return rows


class _Index:
    def __init__(self) -> None:
        self.rows = _passages()
        full = [" ".join((r["title"], r["text"], r.get("extra", ""))) for r in self.rows]
        self.found = [concepts_in(t) for t in full]
        n = len(full)
        self.idf = {k: math.log(1 + n / (1 + sum(k in f for f in self.found))) for k in CONCEPTS}
        self.vec = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True, min_df=1)
        self.letters = self.vec.fit_transform([norm(t) for t in full])
        self.weights = [self._weigh(f) for f in self.found]

    def _weigh(self, found: dict[str, int]) -> dict[str, float]:
        w = {k: self.idf[k] * (1 + math.log(c)) for k, c in found.items()}
        size = math.sqrt(sum(v * v for v in w.values())) or 1.0
        return {k: v / size for k, v in w.items()}

    def search(self, query: str) -> list[tuple[float, int, list[str]]]:
        q_concepts = self._weigh(concepts_in(query))
        letters = np.asarray((self.letters @ self.vec.transform([norm(query)]).T).todense()).ravel()
        out = []
        for i, w in enumerate(self.weights):
            shared = sorted(q_concepts.keys() & w.keys(), key=lambda k: -q_concepts[k] * w[k])
            cos = sum(q_concepts[k] * w[k] for k in shared)
            covered = sum(q_concepts[k] ** 2 for k in shared)  # how much of the question is answered
            score = 0.45 * cos + 0.35 * covered + 0.6 * float(letters[i])
            out.append((score, i, shared))
        return sorted(out, key=lambda x: -x[0])


@lru_cache(maxsize=1)
def index() -> _Index:
    return _Index()


MIN_SCORE = 0.2


def related_questions(query: str, limit: int = 3) -> list[dict[str, Any]]:
    q = concepts_in(query)
    asked = sum(index().idf[k] for k in q)
    scored = []
    for item in QUESTIONS:
        text = " ".join([*item["title"].values(), *item["machine"]["concepts"],
                         *(p["name"][lang] for p in item["positions"] for lang in ("tr", "en"))])
        shared = q.keys() & concepts_in(text).keys()
        if shared:
            scored.append((sum(index().idf[k] for k in shared), item))
    top = max((s for s, _ in scored), default=0)
    return [{"id": i["id"], "title": i["title"]} for s, i in sorted(scored, key=lambda x: -x[0])[:limit] if s >= max(0.6 * top, 0.5 * asked)]


def search(query: str, per_book: int = 3) -> dict[str, Any]:
    """Passages from Tahdhīb, Taḥrīr and Gelenbevî side by side, then from the other books."""
    query = query.strip()[:400]
    columns: dict[str, list[dict[str, Any]]] = {b: [] for b in BOOKS}
    if query:
        idx = index()
        for score, i, shared in idx.search(query):
            if score < MIN_SCORE:
                break
            r = idx.rows[i]
            if len(columns[r["book"]]) < per_book:
                columns[r["book"]].append({
                    "page": r["page"], "title": r["title"], "text": r["text"], "tr": r.get("tr"), "en": r.get("en"),
                    "url": r.get("url"), "status": r["status"], "status_label": SOURCE_STATUS[r["status"]],
                    "score": round(score, 3), "shared_concepts": shared,
                })
    names = {k: {"tr": v[0].split("|")[0], "ar": v[1].split("|")[0], "en": v[2].split("|")[0]} for k, v in CONCEPTS.items()}
    return {
        "query": query,
        "concepts": [{"id": k, **names[k]} for k in concepts_in(query)],
        "concept_names": names,
        "main": [{"book": b, "title": BOOKS[b], "hits": columns[b]} for b in MAIN_BOOKS],
        "others": [{"book": b, "title": BOOKS[b], "hits": h} for b, h in columns.items() if b not in MAIN_BOOKS and h],
        "questions": related_questions(query) if query else [],
        "local_pdf_text": LOCAL_INDEX_PATH.exists(),
    }
