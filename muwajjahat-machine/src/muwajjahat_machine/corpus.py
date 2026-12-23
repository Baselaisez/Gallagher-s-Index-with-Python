"""Source-text citation extractor for Burhān-ı Gelenbevî and Taḥrīr al-Qawāʿid al-Manṭiqiyya."""

from __future__ import annotations

import json
import os
import re
from dataclasses import asdict, dataclass
from pathlib import Path

try:
    import pymupdf as fitz  # PyMuPDF
except ImportError:  # pragma: no cover
    fitz = None  # type: ignore[assignment]


from .analytics import DEFAULT_DATA_DIR



def _resources_dir() -> Path:
    """Folder with your own book PDFs: MUWAJJAHAT_SOURCES, else <project>/sources, else the v1.7 folder."""
    if env := os.environ.get("MUWAJJAHAT_SOURCES"):
        return Path(env)
    local = DEFAULT_DATA_DIR.parent / "sources"
    return local if local.is_dir() else Path(r"F:\İlmî\Mantık Makinesi Kaynakları")


DEFAULT_RESOURCES_DIR = _resources_dir()
DEFAULT_DOWNLOADS_DIR = Path.home() / "Downloads"
DEFAULT_CITATIONS_PATH = DEFAULT_DATA_DIR / "source_citations.json"
DEFAULT_JUMAL_TEXT_PATH = DEFAULT_DATA_DIR / "khunaji_jumal.txt"


# How close a displayed text stands to its book. Shown next to every citation and claim.
SOURCE_STATUS: dict[str, dict[str, str]] = {
    "quoted": {"tr": "Metinden alıntı, sayfası ile", "en": "Quoted from the text, with page", "ar": "نص منقول مع الصفحة"},
    "catalogue": {"tr": "Fihrist özeti; metinle karşılaştırılmalı", "en": "Catalogue summary; compare with the text", "ar": "تلخيص فهرسي"},
    "paraphrase": {"tr": "Sayfasız özet; alıntı değildir", "en": "Summary without a page; not a quotation", "ar": "تلخيص بلا صفحة، ليس نصًا"},
    "derived": {"tr": "Motorun çıkarımı", "en": "Derived by the engine", "ar": "مستنبط"},
    "modern": {"tr": "Modern yorum", "en": "Modern interpretation", "ar": "تأويل حديث"},
}


def source_status(book_id: str, page: int) -> str:
    if page == 0:
        return "paraphrase"
    return "catalogue" if book_id in {"taftazani_tahdhib", "samarqandi_sahaif"} else "quoted"


_TURKISH = set("ğĞıİşŞāĀīĪūŪ")


def clean_gelenbevi(text: str) -> str:
    """The PDF's Arabic font has no usable character table, so its Arabic comes out as nonsense letters.
    Mark those places instead of showing them, and join words split at a line end."""

    def broken(word: str) -> bool:
        return any("\u0590" <= c <= "\u06ff" or ("\u0100" <= c <= "\u017f" and c not in _TURKISH) for c in word)

    out: list[str] = []
    for word in text.split():
        if not broken(word):
            out.append(word)
        elif not out or out[-1] != "[Arapça ibâre]":
            out.append("[Arapça ibâre]")
    joined = re.sub(r"(\w)- (?=[a-zçğıöşüâîû])", r"\1", " ".join(out))
    return re.sub(r"\(\[ ?\)?(?=\[Arapça)|\(\[ \)", "", joined)


@dataclass(frozen=True, slots=True)
class Citation:
    """A grounded citation to a specific page and excerpt in one of the source texts."""

    book_id: str        # "gelenbevi" or "tahrir"
    book_title: str
    topic: str
    page: int           # 1-indexed PDF page (or canonical section marker 0 if image-only OCR absent)
    matched_term: str
    excerpt: str
    status: str = ""    # one of SOURCE_STATUS; worked out from the book when left empty

    def __post_init__(self) -> None:
        if not self.status:
            object.__setattr__(self, "status", source_status(self.book_id, self.page))

    def as_dict(self) -> dict:
        excerpt = clean_gelenbevi(self.excerpt) if self.book_id == "gelenbevi" else self.excerpt
        return {**asdict(self), "excerpt": excerpt, "status_label": SOURCE_STATUS[self.status]}


# Search patterns across both Latin-script Ottoman Turkish (Tercüme-i Burhân-ı Gelenbevî)
# and Arabic script (if a text-layered Arabic PDF is present).
TOPIC_SEARCH_PATTERNS: dict[str, dict[str, list[str]]] = {
    "muwajjahat_overview": {
        "tr": ["muveccehat", "kaziye-i muveccehe", "besait-i meshure"],
        "ar": ["الموجهات", "القضايا الموجهة"],
    },
    "daruriyya_mutlaqa": {
        "tr": ["zaruriyye-i mutlaka", "zaruriyye-i mutlakadir"],
        "ar": ["الضرورية المطلقة"],
    },
    "daima_mutlaqa": {
        "tr": ["daime-i mutlaka", "daime-i mutlakadir"],
        "ar": ["الدائمة المطلقة"],
    },
    "mashruta_amma": {
        "tr": ["mesruta-i amme", "mesruta-i ammedir"],
        "ar": ["المشروطة العامة"],
    },
    "urfiyya_amma": {
        "tr": ["orfiyye-i amme", "orfiyye-i ammedir"],
        "ar": ["العرفية العامة"],
    },
    "mutlaqa_amma": {
        "tr": ["mutlaka-i amme", "mutlaka-i ammedir"],
        "ar": ["المطلقة العامة"],
    },
    "mumkina_amma": {
        "tr": ["mumkine-i amme", "mumkine-i ammedir"],
        "ar": ["الممكنة العامة"],
    },
    "waqtiyya_mutlaqa": {
        "tr": ["vaktiyye-i mutlaka", "vaktiyye-i mutlakadir"],
        "ar": ["الوقتية المطلقة"],
    },
    "muntashira_mutlaqa": {
        "tr": ["muntesire-i mutlaka", "muntesire-i mutlakadir"],
        "ar": ["المنتشرة المطلقة"],
    },
    "mashruta_khassa": {
        "tr": ["mesruta-i hassa", "muveccehat-i murekkebeden evvel"],
        "ar": ["المشروطة الخاصة"],
    },
    "urfiyya_khassa": {
        "tr": ["orfiyye-i hassa"],
        "ar": ["العرفية الخاصة"],
    },
    "wujudiyya_la_daruriyya": {
        "tr": ["vucudiyye-i la-zaruriyye", "la-zaruriyye"],
        "ar": ["الوجودية اللاضرورية"],
    },
    "wujudiyya_la_daima": {
        "tr": ["vucudiyye-i la-daime", "la-daime"],
        "ar": ["الوجودية اللادائمة"],
    },
    "waqtiyya": {
        "tr": ["vaktiyye", "vakt-i muayyen"],
        "ar": ["الوقتية"],
    },
    "muntashira": {
        "tr": ["muntesire", "vaktin ma"],
        "ar": ["المنتشرة"],
    },
    "mumkina_khassa": {
        "tr": ["mumkine-i hassa", "selb-i zaruret anil-canibeyn"],
        "ar": ["الممكنة الخاصة"],
    },
    "tanaqud": {
        "tr": ["tenakuz", "nakiz-i hakiki"],
        "ar": ["التناقض"],
    },
    "aks_mustawi": {
        "tr": ["aks-i mustevi", "hangi kaziyye hangi kaziyyeye munakis"],
        "ar": ["العكس المستوي"],
    },
    "aks_naqid": {
        "tr": ["aks-i nakiz"],
        "ar": ["عكس النقيض"],
    },
    "qiyas_general": {
        "tr": ["fasl-i hamis: muhtelitat", "tarif-i kiyas"],
        "ar": ["القياس الاقتراني"],
    },
    "mukhtalitat_f1": {
        "tr": ["sekl-i evvel ve salisde cihet hasebiyle", "vasfiyyat-i erbaadan"],
        "ar": ["المختلطات", "الشكل الأول"],
    },
    "mukhtalitat_f2": {
        "tr": ["sekl-i saninin cihet hasebiyle sart-i intaci", "devam-i zati"],
        "ar": ["الشكل الثاني"],
    },
    "mukhtalitat_f3": {
        "tr": ["sekl-i evvel ve salisde cihet hasebiyle", "sekl-i salisde aks-i sugra"],
        "ar": ["الشكل الثالث"],
    },
    "mukhtalitat_f4": {
        "tr": ["sekl-i rabii cihet hasebiyle sarti", "sekl-i rabiin durub-i naticesi sekiz"],
        "ar": ["الشكل الرابع"],
    },
    "iktirani_sharti": {
        "tr": ["iktiraniyyat-i sartiyye", "fasl-i sadis: iktiraniyyat-i sartiyye", "muttasilateyn"],
        "ar": ["الاقترانيات الشرطية", "الشرطيات"],
    },
    "qiyas_istisnai": {
        "tr": ["kiyas-i istisnai", "istisnasi ayn-i mukaddem", "istisnasi nakiz-i tali"],
        "ar": ["القياس الاستثنائي"],
    },
    "qiyas_mukassem": {
        "tr": ["kiyas-i mukassem", "mefsuletun-netaic"],
        "ar": ["قياس المقسم"],
    },
    "qiyas_murekkeb": {
        "tr": ["kiyas-i murekkeb", "mevsul", "mefsul"],
        "ar": ["القياس المركب", "موصول النتائج", "مفصول النتائج"],
    },
    "qiyas_hulf": {
        "tr": ["kiyas-i hulf", "tarik-i hulf"],
        "ar": ["قياس الخلف"],
    },
    "mevadd_edille": {
        "tr": ["mevadd-i edille", "yakiniyyat", "evveliyat", "mucerrebat"],
        "ar": ["مواد الأدلة", "اليقينيات"],
    },
    "sinaat_hams": {
        "tr": ["sinaat-i hams", "burhan", "cedel", "hitabet"],
        "ar": ["الصناعات الخمس"],
    },
    "burhan_limmi_inni": {
        "tr": ["delil-i limmi", "delil-i inni"],
        "ar": ["البرهان اللمي", "البرهان الإني"],
    },
    "safsata_mugalata": {
        "tr": ["safsata", "mugalata", "musadere"],
        "ar": ["السفسطة", "المغالطة"],
    },
    "qiyas_musawat": {
        "tr": ["mukaddime-i ecnebiyye", "kiyas-i musavat"],
        "ar": ["قياس المساواة", "المقدمة الأجنبية"],
    },
    "nisab_erbaa": {
        "tr": ["dort nisbet", "tesavi", "tebayun", "umum ve husus"],
        "ar": ["النسب الأربع", "التساوي", "التباين"],
    },
    "kavl_sarih": {
        "tr": ["kavl-i sarih", "tam tanim", "resm-i tam", "devr-i tekaddumi"],
        "ar": ["القول الشارح", "الحد التام", "الرسم التام"],
    },
    "kulliyat_hams": {
        "tr": ["bes kulli", "hakiki cins", "fasil", "hassa"],
        "ar": ["الكليات الخمس", "الجنس", "الفصل", "الخاصة"],
    },
}

# Section summaries for Tahrir al-Qawa'id al-Mantiqiyya, whose PDF is images only. They were written
# for this program, carry page 0 and the status "paraphrase", and must not be cited as the book's words.
_CANONICAL_TAHRIR_REFS: dict[str, tuple[str, str]] = {
    "muwajjahat_overview": (
        "المقالة الثانية / الفصل الثالث: في القضايا الموجهة (١٣ قضية مشهورة)",
        "الرسالة الشمسية وتحرير القواعد المنطقية: تقسيم الموجهات إلى بسائط (الضرورية، الدائمة، المشروطة العامة، العرفية العامة، المطلقة العامة، الممكنة العامة) ومركبات (المشروطة الخاصة، العرفية الخاصة، الوجوديتان، الوقتية، المنتشرة، الممكنة الخاصة).",
    ),
    "tanaqud": (
        "المقالة الثالثة / الفصل الأول: في التناقض",
        "نقيض الضرورية الممكنة العامة، ونقيض الدائمة المطلقة العامة، ونقيض المشروطة العامة الحينية الممكنة، ونقيض العرفية العامة الحينية المطلقة؛ أما المركبات فنقيضها منفصلة مانعة الخلو من نقيضي جزأيها.",
    ),
    "aks_mustawi": (
        "المقالة الثالثة / الفصل الثاني: في العكس المستوي",
        "السالبة الكلية الدائمة تنعكس كنفسها، وفي عكس الضرورية خلاف: دائمة أو ضرورية (يراجع المتن)، ومن العامتين كالعرفية العامة، ومن الخاصتين كالعرفية اللادائمة في البعض؛ والموجبة من الأربع الأول كالحينية المطلقة، ومن الخاصتين كالحينية اللادائمة، والممكنتان لا تنعكسان؛ والسالبة الجزئية لا تنعكس إلا في الخاصتين كالعرفية الخاصة.",
    ),
    "aks_naqid": (
        "المقالة الثالثة / الفصل الثالث: في عكس النقيض",
        "مذهب المتأخرين (عكس النقيض المخالف): جعل نقيض المحمول موضوعاً وعين الموضوع محمولاً مع مخالفة الكيف وبقاء الصدق.",
    ),
    "mukhtalitat_f1": (
        "المقالة الثالثة / في القياس والمختلطات: الشكل الأول",
        "شرائط الشكل الأول بحسب الجهة: فعلية الصغرى؛ والنتيجة تتبع الكبرى إن لم تكن إحدى الوصفيات الأربع، وإلا فالصغرى محذوفة اللادوام واللاضرورة والضرورة المختصة بها مع ضم لادوام الكبرى.",
    ),
    "mukhtalitat_f2": (
        "المقالة الثالثة / في المختلطات: الشكل الثاني",
        "شرائط الشكل الثاني بحسب الجهة: صدق الدوام الذاتي على الصغرى أو كون الكبرى من القضايا الست المنعكسة السوالب، وألا تستعمل الممكنة إلا مع الضرورية أو المشروطتين في الكبرى.",
    ),
    "mukhtalitat_f3": (
        "المقالة الثالثة / في المختلطات: الشكل الثالث",
        "شرائط الشكل الثالث بحسب الجهة: فعلية الصغرى؛ والنتيجة كبرى إن لم تكن من الوصفيات الأربع، وإلا فعكس الصغرى بعد حذف القيود المذكورة.",
    ),
    "mukhtalitat_f4": (
        "المقالة الثالثة / في المختلطات: الشكل الرابع",
        "شرائط الشكل الرابع: فعلية المقدمتين، وانعكاس السالبة المستعملة، وإثبات الضروب الثمانية للمتأخرين بانعكاس السالبة الجزئية من الخاصتين.",
    ),
    "iktirani_sharti": (
        "المقالة الثالثة / في الاقترانيات الشرطية",
        "الشرطيات المتصلة تنعقد في الأشكال الأربعة والنتيجة في اللزوم والاتفاق تتبع أخس المقدمتين، والرابع يختص بالضروب الخمسة.",
    ),
    "qiyas_istisnai": (
        "المقالة الثالثة / في القياس الاستثنائي",
        "في المتصلة: وضع المقدم ينتج وضع التالي، ورفع التالي ينتج رفع المقدم؛ وفي المنفصلة الحقيقية أربعة ضروب، وفي مانعة الجمع ضربان، وفي مانعة الخلو ضربان.",
    ),
    "qiyas_mukassem": (
        "المقالة الثالثة / في قياس المقسم",
        "تركيب المنفصلة المانعة الخلو مع الحمليات المشتركة في المحمول لإنتاج نتيجة كلية.",
    ),
    "qiyas_murekkeb": (
        "المقالة الثالثة / في القياس المركب",
        "ما يتركب من أقيسة متسلسلة موصول النتائج أو مفصول النتائج.",
    ),
    "mevadd_edille": (
        "المقالة الرابعة / في مواد الأقيسة",
        "تقسيم مواد الأدلة إلى اليقينيات (البديهيات الست والنظريات) والمشهورات والمسلمات والمقبولات والمظنونات والمخيلات والوهميات.",
    ),
    "sinaat_hams": (
        "المقالة الرابعة / في الصناعات الخمس",
        "البرهان والجدل والخطابة والشعر والمغالطة.",
    ),
    "burhan_limmi_inni": (
        "المقالة الرابعة / في البرهان اللمي والإنّي",
        "إن كان الأوسط علة للنسبة في الذهن والخارج معاً فهو برهان لمّي، وإن كان علة للتصديق في الذهن فقط فهو برهان إنّي.",
    ),
    "nisab_erbaa": (
        "المقالة الأولى / في النسب الأربع",
        "النسب بين الكليين أربع: التساوي، والعموم والخصوص مطلقاً، والعموم والخصوص من وجه، والتباين.",
    ),
    "kavl_sarih": (
        "المقالة الأولى / في القول الشارح",
        "التعريف إما حد تام (جنس قريب وفصل قريب) أو حد ناقص أو رسم تام (جنس قريب وخاصة) أو رسم ناقص، وشرطه المساواة واجتناب الدور.",
    ),
}


def _normalize_arabic(text: str) -> str:
    """Normalize Arabic diacritics and spacing for robust substring matching."""
    text = re.sub(r"[\u064B-\u065F\u0670\u0640]", "", text)
    text = text.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا")
    text = text.replace("ى", "ي").replace("ة", "ه")
    text = re.sub(r"\s+", " ", text)
    return text


def _normalize_turkish(text: str) -> str:
    """Normalize Ottoman-transliterated Turkish (circumflexes, hamza/ayn marks, soft-hyphens)."""
    t = re.sub(r"\u00ad\s*", "", text).lower()
    t = t.replace("â", "a").replace("î", "i").replace("û", "u")
    t = t.replace("ş", "s").replace("ğ", "g").replace("ç", "c").replace("ö", "o").replace("ü", "u").replace("ı", "i")
    t = t.replace("‘", "").replace("’", "").replace("'", "").replace("ʼ", "").replace("-", " ")
    t = re.sub(r"\s+", " ", t)
    return t


def discover_source_pdfs(downloads_dir: Path = DEFAULT_DOWNLOADS_DIR) -> dict[str, Path]:
    """Dynamically locate source PDFs in `F:\\İlmî\\Mantık Makinesi Kaynakları` and fallback Downloads."""
    found: dict[str, Path] = {}
    search_dirs = [DEFAULT_RESOURCES_DIR, downloads_dir]
    for sdir in search_dirs:
        if not sdir.exists():
            continue
        for pdf in sdir.glob("*.pdf"):
            name = pdf.name
            if "Burhan" in name and "Gelenbev" in name and "gelenbevi" not in found:
                found["gelenbevi"] = pdf
            elif "تحرير" in name and "القواعد" in name and "المنطقية" in name and "tahrir" not in found:
                found["tahrir"] = pdf
            elif "تهذيب" in name and "المنطق" in name and "taftazani_tahdhib" not in found:
                found["taftazani_tahdhib"] = pdf
            elif "Mantık" in name and "Risale" in name and "mantik_risaleleri" not in found:
                found["mantik_risaleleri"] = pdf
            elif "الصحائف" in name and "samarqandi_sahaif" not in found:
                found["samarqandi_sahaif"] = pdf
    return found


# Cover-to-cover catalog extracted from متن تهذيب المنطق والكلام.pdf (pp. 4–127)
# because the 1912 Cairo lithograph scan has no embedded OCR text layer.
# These are summaries (status "catalogue"), not transcriptions.
_TAHDHIB_SECTIONS: list[tuple[int, str, str]] = [
    (4, "مقدمة المنطق والدلالة (المطابقة والتضمن والالتزام)", "تصور وتصديق، العلم إن كان إذعاناً للنسبة فتصديق وإلا فتصور؛ دلالة اللفظ مطابقة وتضمن والتزام — dalala mutabaqa tadamun iltizam tasavvur tasdik"),
    (5, "الكليات الخمس والنسب الأربع", "المفهوم إن امتنع فرض صدقه فجزئي وإلا فكلي؛ التباين والتساوي والعموم والخصوص مطلقاً ومن وجه؛ الجنس والنوع والفصل والخاصة والعرض العام — kulliyat khams nisab"),
    (7, "المعرّف (الحد والرسم) والتصديقات", "التعريف بالفصل القريب حد وبالخاصة رسم؛ القضية حملية أو شرطية — kavl sarih definition qadiyya"),
    (8, "الموضوع والعدول والموجهات الخمس عشرة", "لا بد في الموجبة من وجود الموضوع محققا (الخارجية) أو مقدرا (الحقيقية) أو ذهنا (الذهنية)؛ وقد تقيد بالمعدولة والموجهات البسائط والمركبات — madula empty subject muwajjahat kharijiyya"),
    (9, "أقسام الشرطية والتناقض", "الشرطية متصلة لزومية واتفاقية ومنفصلة حقيقية ومانعة جمع ومانعة خلو؛ التناقض اختلاف قضيتين وشرط المركبات الترديد — shartiyyat muttasila munfasila tanaqud"),
    (10, "العكس المستوي", "العكس المستوي تبديل طرفي القضية مع بقاء الصدق والكيف؛ الدائمتان والعامتان تنعكس حينية مطلقة والخاصتان حينية لا دائمة — aks mustawi conversion"),
    (11, "عكس النقيض والقياس والأشكال الأربعة", "عكس النقيض تبديل نقيضي الطرفين؛ القياس استثنائي واقتراني؛ شرائط الشكل الأول والثاني والثالث والرابع — aks naqid qiyas figures"),
    (13, "الشرطيات والاستثنائي والاستقراء والتمثيل والدوران والصناعات الخمس", "الاستثنائي وضع المقدم ورفع التالي؛ الاستقراء تصفح الجزئيات والتمثيل الدوران والترديد؛ البرهاني لمي وإني والجدلي والخطابي والشعري والسفسطي — istithnai istiqra tamthil dawaran tardid burhan limmi inni"),
    (14, "أجزاء العلوم الثلاثة (الموضوع والمبادئ والمسائل)", "أجزاء العلوم ثلاثة الموضوعات والمبادي وهي حدود الموضوعات وأجزاؤها ومقدمات والمسائل — ajza ulum sciences"),
    (16, "قسم الكلام — وجوب النظر والمعرفة", "النظر حركة النفس في المعقولات ووجوبه بالسمع والعقل ودفع الدور — wujub nazar kalam"),
    (19, "الوجود الذهني ونفي الحال", "الوجود العيني والذهني، والدليل على الذهني الحكم الإيجابي على الممتنعات والمعدوم ليس بشيء ولا واسطة — wujud dhihni hal non-existent"),
    (24, "أقسام الإمكان والحاجة إلى المؤثر وما لم يجب لم يوجد", "الإمكان الذاتي والاستقبالي والاستعدادي؛ ما لم يجب لم يوجد وترجيح المختار أحد المتساويين كالهارب والرغيفين — imkan istiqbali istidadi preponderance choice"),
    (30, "التقابل الأربعة (التضايف، التضاد، العدم والملكة، الإيجاب والسلب)", "أقسام التقابل الأربعة التضايف والتضاد والملكة والعدم والإيجاب والسلب — four oppositions tadadd tadayuf malaka"),
    (31, "العلة والمعلول وبطلان الواحد لا يصدر عنه إلا الواحد", "العلة التامة والفاعلية والغائية؛ تفنيد قاعدة لا يصدر عن الواحد إلا الواحد بالاعتبار العقلي — cause effect ex uno"),
    (33, "استحالة الدور والتسلسل وبرهان التطبيق", "الدور والتسلسل وبرهان التطبيق لإبطال اللانهاية — dawr tasalsul tatbiq infinite regress"),
    (57, "الجزء الذي لا يتجزأ (مذهب المتكلمين vs الفلاسفة)", "إثبات الجزء الذي لا يتجزأ ورد مذهب الهيولى والصورة — atomism juz la yatajazza hylomorphism"),
    (77, "الإلهيات والتنزيهات وبرهان التمانع", "إثبات الواجب بذاته وتوحيده بدليل التمانع (لو كان فيهما آلهة إلا الله لفسدتا) — ilahiyyat tamanu tawhid"),
    (80, "الصفات الوجودية وعلم الله بالجزئيات", "الصفات لا عين ولا غير؛ العلم لا يتغير بتغير المعلوم إذ التغير في الإضافة لا في المضاف — sifat Attributes knowledge particulars"),
    (85, "رؤية الله (الأحوال)", "الحق أنه تعالى يصح أن يرى من غير جهة ولا مقابلة — ruyatullah vision of god"),
    (88, "الكسب وخلق أفعال العباد والحسن والقبح", "موجد فعل العبد هو الله وللعبد الكسب؛ الحسن والقبح بالشرع لا بالعقل عند الأشاعرة — kasb free will good evil"),
    (93, "التكليف بما لا يطاق وتكليف أبي لهب", "عدم التكليف بالممتنع لذاته وجواز تكليف الممتنع لسابق العلم كإيمان أبي لهب — taklif impossibility foreknowledge"),
    (104, "المعاد وإعادة المعدوم وشبهة الآكل والمأكول", "جواز إعادة المعدوم لأن الإمكان الذاتي لا يزول؛ والرد على شبهة أكل الإنسان إنساناً بإبقاء الأجزاء الأصلية — maad resurrection cannibal"),
    (113, "حقيقة الإيمان والتصديق والإذعان", "الإيمان تصديق النبي مع الإذعان والقبول وكونه فعلاً اختيارياً بكسب التصديق — iman belief voluntarism tasdiq"),
]

# Thematic cover-to-cover index from 1291- الصحائف الإلهية للشمس السمرقندي (520 pp.)
_SAHAIF_SECTIONS: list[tuple[int, str, str]] = [
    (65, "المقصد الأول: ماهية علم الكلام وأقسام الموجودات", "علم الكلام وأقسام الموجودات والشاملة — kalam umumri amme ontology"),
    (73, "الصحيفة الأولى: في الموجود (اشتراكه المعنوي وزيادته على الماهيات)", "الوجود مشترك معنوي بين الموجودات والوجود زائد على الماهيات في الممكنات — wujud mahiyya ziyada univocity"),
    (86, "الصحيفة الثانية: في الموجود والمعدوم وإعادة المعدوم ونفي الحال", "الرد على القول بشيئية المعدوم، ونفي الحال الواسطة، والفرق بين الموجود والوجودي والمعدوم والعدمي (ص 95) — mawjud wujudi madum adami hal"),
    (97, "الصحيفة الثالثة: في تحقيق الماهية وأجزائها وجعلها", "الماهية وأجزاؤها وأقسامها وجعل الماهية — mahiyya quiddity"),
    (108, "الصحيفة الرابعة: في لواحق الوجود (التعيين والوحدة والحدوث)", "التعيين والتشخص والوحدة والكثرة والحدوث والقدم — taayyun wahda huduth qidam"),
    (123, "الصحيفة الخامسة: في الواجب والممكن والممتنع", "معنى الواجب والممكن والممتنع وأحكام الإمكان — wajib mumkin mumtani imkan"),
    (131, "الصحيفة السادسة: في العلة والمعلول وإبطال الدور والتسلسل (ص 141)", "العلة الفاعلية والغائية وإبطال الدور المصرح والمضمر والتسلسل ببرهان التطبيق والأسد — dawr tasalsul tatbiq illa"),
    (152, "امتناع الترجيح بلا مرجح وحاجة الأثر واجتماع علتين (ص 152–164)", "امتناع ترجح أحد طرفي الممكن لا لمرجح؛ المعلول الشخصي لا تجتمع عليه علتان مستقلتان — tarjih murajjih ijtima illatayn"),
    (165, "القسم الثاني: الأعراض والإدراكات والزمان والحركة (ص 165–252)", "العلم والإدراك والمشاعر والحركة والزمان وبقاء العرض (ص 247) — araz baqa zaman haraka"),
    (253, "القسم الثالث: الجواهر الجرمانية والروحانية والنفس (ص 253–294)", "الجزء الذي لا يتجزأ والهيولى وحقيقة النفس الإنسانية الناطقة — jawhar juz nafs atomism"),
    (306, "المقصد الثاني: إثبات وجود الواجب ووحدانيته وإرادته وعلمه", "الاستدلال على وجود الواجب والوحدانية والصفات والإرادة — wajib wujud tawhid irada"),
    (360, "رؤية الله تعالى والصفات السلبية والقدرة وأفعال العباد", "جواز رؤية الله بغير جهة ومقابلة؛ شمول القدرة وأفعال العباد — ruyatullah qudra ikhtiyar"),
    (399, "حدوث العالم والنبوة والمعاد والإيمان والتكليف (ص 399–493)", "حدوث العالم؛ النبوة والوحي؛ المعاد؛ الإيمان؛ الحسن والقبح؛ التكليف بما لا يطاق (ص 470) — huduth nubuvvet maad taklif"),
]


class SourceCorpus:
    """Indexes and retrieves citations across 6 foundational sources."""

    BOOK_TITLES = {
        "gelenbevi": "Tercüme-i Burhân-ı Gelenbevî (برهان الكلنبوي)",
        "tahrir": "Taḥrīr al-Qawāʿid al-Manṭiqiyya fī Sharḥ al-Risāla al-Shamsiyya (تحرير القواعد المنطقية)",
        "khunaji_jumal": "Kitāb al-Jumal fī al-Manṭiq — Afḍal al-Dīn al-Khūnajī (كتاب الجمل — شاملة 719)",
        "taftazani_tahdhib": "Matn Tahdhīb al-Manṭiq wa-l-Kalām — Saʿd al-Dīn al-Taftāzānī (تهذيب المنطق والكلام)",
        "mantik_risaleleri": "Mantık Risâleleri — Cürcânî & Mehmed Hâlis (الصغرى والكبرى والدرة والولدية والغرة وميزان الأذهان)",
        "samarqandi_sahaif": "al-Ṣaḥāʾif al-Ilāhiyya — Shams al-Dīn al-Samarqandī (الصحائف الإلهية)",
    }

    def __init__(self, citations_path: Path = DEFAULT_CITATIONS_PATH) -> None:
        self.citations_path = citations_path
        self._index: dict[str, list[dict]] = {}
        if citations_path.exists():
            self._index = json.loads(citations_path.read_text(encoding="utf-8"))

    def build_index(
        self,
        downloads_dir: Path = DEFAULT_DOWNLOADS_DIR,
        max_hits_per_book: int = 3,
    ) -> dict[str, list[dict]]:
        """Scan both PDFs with PyMuPDF and save citation index to JSON."""
        if fitz is None:
            raise RuntimeError("PyMuPDF (fitz) is required to scan source PDFs.")

        pdfs = discover_source_pdfs(downloads_dir)
        index: dict[str, list[dict]] = {topic: [] for topic in TOPIC_SEARCH_PATTERNS}

        for book_id, pdf_path in pdfs.items():
            doc = fitz.open(str(pdf_path))
            page_texts: list[tuple[int, str, str, str]] = []
            for pno in range(len(doc)):
                raw = doc[pno].get_text("text") or ""
                if raw.strip():
                    page_texts.append((pno + 1, raw, _normalize_turkish(raw), _normalize_arabic(raw)))
            doc.close()

            if not page_texts and book_id == "tahrir":
                # Scanned image-only PDF without OCR text layer: provide canonical section citations
                for topic, (matched, excerpt) in _CANONICAL_TAHRIR_REFS.items():
                    index[topic].append(
                        Citation(
                            book_id="tahrir",
                            book_title=self.BOOK_TITLES["tahrir"] + " [Image PDF]",
                            topic=topic,
                            page=0,
                            matched_term=matched,
                            excerpt=excerpt,
                        ).as_dict()
                    )
                continue

            for topic, lang_map in TOPIC_SEARCH_PATTERNS.items():
                hits: list[dict] = []
                seen_pages: set[int] = set()

                for lang, patterns in lang_map.items():
                    norm_fn = _normalize_turkish if lang == "tr" else _normalize_arabic
                    for orig_pat in patterns:
                        if len(hits) >= max_hits_per_book:
                            break
                        norm_pat = norm_fn(orig_pat)
                        for page_num, raw_text, norm_tr, norm_ar in page_texts:
                            if page_num in seen_pages:
                                continue
                            # Skip TOC pages (11-17) if body pages exist later, prefer body pages (>=20)
                            if page_num < 20:
                                continue
                            haystack = norm_tr if lang == "tr" else norm_ar
                            pos = haystack.find(norm_pat)
                            if pos != -1:
                                clean_raw = re.sub(r"\s+", " ", raw_text).strip()
                                ratio = pos / max(len(haystack), 1)
                                approx = int(ratio * len(clean_raw))
                                start = max(0, approx - 90)
                                end = min(len(clean_raw), approx + 260)
                                snippet = clean_raw[start:end].strip()
                                if start > 0:
                                    snippet = "…" + snippet
                                if end < len(clean_raw):
                                    snippet = snippet + "…"
                                hits.append(
                                    Citation(
                                        book_id=book_id,
                                        book_title=self.BOOK_TITLES[book_id],
                                        topic=topic,
                                        page=page_num,
                                        matched_term=orig_pat,
                                        excerpt=snippet,
                                    ).as_dict()
                                )
                                seen_pages.add(page_num)
                                if len(hits) >= max_hits_per_book:
                                    break
                index[topic].extend(hits)

        self._index = index
        self.citations_path.parent.mkdir(parents=True, exist_ok=True)
        self.citations_path.write_text(
            json.dumps(index, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        return index

    def get_citations(self, topic: str) -> list[Citation]:
        """Return indexed citations for a given topic key."""
        rows = self._index.get(topic, [])
        return [Citation(**{k: v for k, v in row.items() if k != "status_label"}) for row in rows]

    def _search_khunaji(self, query: str, max_hits: int) -> list[Citation]:
        if not DEFAULT_JUMAL_TEXT_PATH.exists():
            return []
        raw_all = DEFAULT_JUMAL_TEXT_PATH.read_text(encoding="utf-8")
        pages = re.split(r"=== PAGE (\d+) ===", raw_all)
        norm_q_ar = _normalize_arabic(query)
        norm_q_tr = _normalize_turkish(query)
        hits: list[Citation] = []
        # pages = ["", "1", page1_txt, "2", page2_txt, ...]
        for idx in range(1, len(pages) - 1, 2):
            pnum = int(pages[idx])
            txt = pages[idx + 1].strip()
            norm_txt = _normalize_arabic(txt)
            pos = norm_txt.find(norm_q_ar) if norm_q_ar else -1
            if pos == -1 and norm_q_tr:
                pos = _normalize_turkish(txt).find(norm_q_tr)
            if pos != -1:
                clean = re.sub(r"\s+", " ", txt).strip()
                ratio = pos / max(len(norm_txt), 1)
                approx = int(ratio * len(clean))
                s = max(0, approx - 80)
                e = min(len(clean), approx + 240)
                snip = ("…" if s > 0 else "") + clean[s:e].strip() + ("…" if e < len(clean) else "")
                hits.append(
                    Citation(
                        book_id="khunaji_jumal",
                        book_title=self.BOOK_TITLES["khunaji_jumal"],
                        topic=query,
                        page=pnum,
                        matched_term=query,
                        excerpt=snip,
                    )
                )
                if len(hits) >= max_hits:
                    break
        return hits

    def _search_tahdhib(self, query: str, max_hits: int) -> list[Citation]:
        norm_q_ar = _normalize_arabic(query)
        norm_q_tr = _normalize_turkish(query)
        hits: list[Citation] = []
        for pno, title, body in _TAHDHIB_SECTIONS:
            combined = f"{title} — {body}"
            if (norm_q_ar and norm_q_ar in _normalize_arabic(combined)) or (
                norm_q_tr and norm_q_tr in _normalize_turkish(combined)
            ):
                hits.append(
                    Citation(
                        book_id="taftazani_tahdhib",
                        book_title=self.BOOK_TITLES["taftazani_tahdhib"],
                        topic=query,
                        page=pno,
                        matched_term=query,
                        excerpt=f"[{title}] {body.split(' — ')[0]}",
                    )
                )
                if len(hits) >= max_hits:
                    break
        return hits

    def _search_sahaif(self, query: str, max_hits: int) -> list[Citation]:
        norm_q_ar = _normalize_arabic(query)
        norm_q_tr = _normalize_turkish(query)
        hits: list[Citation] = []
        for pno, title, body in _SAHAIF_SECTIONS:
            combined = f"{title} — {body}"
            if (norm_q_ar and norm_q_ar in _normalize_arabic(combined)) or (
                norm_q_tr and norm_q_tr in _normalize_turkish(combined)
            ):
                hits.append(
                    Citation(
                        book_id="samarqandi_sahaif",
                        book_title=self.BOOK_TITLES["samarqandi_sahaif"],
                        topic=query,
                        page=pno,
                        matched_term=query,
                        excerpt=f"[{title}] {body.split(' — ')[0]}",
                    )
                )
                if len(hits) >= max_hits:
                    return hits

        pdfs = discover_source_pdfs()
        if fitz is not None and "samarqandi_sahaif" in pdfs and len(hits) < max_hits:
            doc = fitz.open(str(pdfs["samarqandi_sahaif"]))
            for _, title, page in doc.get_toc():
                if page < 1:
                    continue
                if (norm_q_ar and norm_q_ar in _normalize_arabic(title)) or (
                    norm_q_tr and norm_q_tr in _normalize_turkish(title)
                ):
                    hits.append(
                        Citation(
                            book_id="samarqandi_sahaif",
                            book_title=self.BOOK_TITLES["samarqandi_sahaif"],
                            topic=query,
                            page=page,
                            matched_term=query,
                            excerpt=f"[TOC s. {page}] {title}",
                        )
                    )
                    if len(hits) >= max_hits:
                        break
            doc.close()
        return hits

    def search_live(self, query: str, book_id: str = "gelenbevi", max_hits: int = 5) -> list[Citation]:
        """Live search across all 6 masterworks or a specific source book."""
        if book_id == "all":
            per_book = max(2, max_hits // 3)
            out: list[Citation] = []
            for bid in ("mantik_risaleleri", "samarqandi_sahaif", "gelenbevi", "khunaji_jumal", "taftazani_tahdhib", "tahrir"):
                out.extend(self.search_live(query, book_id=bid, max_hits=per_book))
            return out[:max_hits]
        if book_id == "khunaji_jumal":
            return self._search_khunaji(query, max_hits)
        if book_id == "taftazani_tahdhib":
            return self._search_tahdhib(query, max_hits)
        if book_id == "samarqandi_sahaif":
            return self._search_sahaif(query, max_hits)

        pdfs = discover_source_pdfs()
        if book_id == "tahrir":
            # Image-only PDF without embedded text: search canonical refs
            norm_q = _normalize_arabic(query)
            norm_tr = _normalize_turkish(query)
            out_t: list[Citation] = []
            for topic, (matched, excerpt) in _CANONICAL_TAHRIR_REFS.items():
                if (norm_q and norm_q in _normalize_arabic(matched + " " + excerpt)) or (
                    norm_tr and norm_tr in _normalize_turkish(topic)
                ):
                    out_t.append(
                        Citation(
                            book_id="tahrir",
                            book_title=self.BOOK_TITLES["tahrir"] + " [Image PDF]",
                            topic=topic,
                            page=0,
                            matched_term=matched,
                            excerpt=excerpt,
                        )
                    )
                    if len(out_t) >= max_hits:
                        break
            return out_t

        if fitz is None or book_id not in pdfs:
            return []
        norm_q_tr = _normalize_turkish(query)
        norm_q_ar = _normalize_arabic(query)
        doc = fitz.open(str(pdfs[book_id]))
        results: list[Citation] = []
        for pno in range(len(doc)):
            raw = doc[pno].get_text("text") or ""
            if not raw.strip():
                continue
            pos = _normalize_turkish(raw).find(norm_q_tr)
            haystack_len = len(_normalize_turkish(raw))
            if pos == -1:
                pos = _normalize_arabic(raw).find(norm_q_ar)
                haystack_len = len(_normalize_arabic(raw))
            if pos != -1:
                clean_raw = re.sub(r"\u00ad\s*", "", raw)
                clean_raw = re.sub(r"\s+", " ", clean_raw).strip()
                ratio = pos / max(haystack_len, 1)
                approx = int(ratio * len(clean_raw))
                start = max(0, approx - 80)
                end = min(len(clean_raw), approx + 250)
                snippet = ("…" if start > 0 else "") + clean_raw[start:end].strip() + ("…" if end < len(clean_raw) else "")
                results.append(
                    Citation(
                        book_id=book_id,
                        book_title=self.BOOK_TITLES[book_id],
                        topic=query,
                        page=pno + 1,
                        matched_term=query,
                        excerpt=snippet,
                    )
                )
                if len(results) >= max_hits:
                    break
        doc.close()
        return results

    def all_topics(self) -> list[str]:
        return list(self._index.keys())
