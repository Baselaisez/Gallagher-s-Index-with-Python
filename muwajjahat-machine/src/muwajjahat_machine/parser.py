"""Trilingual Natural-Language Modal Proposition & Argument Parser (Arabic, Turkish/Ottoman, English)."""

from __future__ import annotations

import re

from .chain_prover import QiyasMurakkabProver, _detect_figure
from .immediate import ImmediateInferenceEngine
from .propositions import Form, Proposition
from .syllogism import LogicSchool, QiyasEngine, Syllogism

# Ordered from most specific (compound murakkabāt) to general (simple basāʾiṭ)
_MODALITY_PATTERNS: list[tuple[str, tuple[str, ...]]] = [
    ("mashruta_khassa", (
        "necessarily while", "mashruta khassa", "meşrûta-i hâssa", "mesruta-i hassa",
        "المشروطة الخاصة", "مشروطة خاصة",
    )),
    ("urfiyya_khassa", (
        "perpetually while", "urfiyya khassa", "örfiyye-i hâssa", "orfiyye-i hassa",
        "العرفية الخاصة", "عرفية خاصة",
    )),
    ("waqtiyya", (
        "specific time, not perpetually", "at a specific time without perpetuity",
        "vaktiyye-i mukayyede", "الوقتية المقيدة",
    )),
    ("muntashira", (
        "unspecified time, not perpetually", "spread-time without perpetuity",
        "münteşire-i mukayyede", "المنتشرة المقيدة",
    )),
    ("wujudiyya_la_daima", (
        "actually, not perpetually", "actually not perpetually", "bi'l-fi‘l lâ-dâim",
        "fiilen ama daima değil", "fiilen ama dâimâ değil", "fiilen fakat daima değil",
        "vücûdiyye-i lâ-dâime", "الوجودية اللادائمة", "لادائمة",
    )),
    ("wujudiyya_la_daruriyya", (
        "actually, not necessarily", "actually not necessarily", "bi'l-fi‘l lâ-zarûr",
        "fiilen ama zorunlu değil", "fiilen fakat zorunlu değil", "bi'l-fiil ama zorunlu değil",
        "vücûdiyye-i lâ-zarûriyye", "الوجودية اللاضرورية", "لاضرورية",
    )),
    ("mumkina_khassa", (
        "contingently", "two-sidedly possible", "special possible", "zorunlu olmadan mümkün",
        "mümkin-i hâssa", "mumkine-i hassa", "الممكنة الخاصة", "ممكنة خاصة",
    )),
    ("mashruta_amma", (
        "necessarily while writing", "necessarily while", "while described", "bi-şartı'l-vasf",
        "olduğu sürece zorunlu", "olduğu sürece zarûrî", "olduğu müddetçe zorunlu",
        "meşrûta-i âmme", "mesruta-i amme", "المشروطة العامة", "مشروطة", "ما دام موصوف",
    )),
    ("urfiyya_amma", (
        "perpetually while", "olduğu sürece dâimâ", "olduğu sürece daima", "olduğu sürece",
        "örfiyye-i âmme", "orfiyye-i amme",
        "العرفية العامة", "عرفية",
    )),
    ("waqtiyya_mutlaqa", (
        "necessarily at a specific time", "belirli bir vakitte zorunlu", "muayyen vakitte",
        "vaktiyye-i mutlaka", "الوقتية المطلقة", "وقتية مطلقة",
    )),
    ("muntashira_mutlaqa", (
        "necessarily at some time", "bazı vakitlerde zorunlu", "belirsiz vakitte",
        "münteşire-i mutlaka", "المنتشرة المطلقة", "منتشرة مطلقة",
    )),
    ("daruriyya_mutlaqa", (
        "necessarily", "zorunlu olarak", "zorunludur", "kesinlikle", "mutlaka",
        "zarûriyye", "zaruriyye", "bil-zarûre", "bi'z-zarûre", "ضروري", "بالضرورة", "الضرورية",
    )),
    ("daima_mutlaqa", (
        "perpetually", "always", "her zaman", "sürekli", "daima", "dâimâ", "dâime",
        "دائماً", "دائما", "الدائمة",
    )),
    ("mumkina_amma", (
        "possibly", "mümkün olarak", "mümkündür", "olabilir", "imkân dahilinde", "imkânla",
        "mumkina", "mümkin", "bi'l-imkân", "bi'l-imkan", "بالإمكان", "ممكنة", "الممكنة العامة",
    )),
    ("mutlaqa_amma", (
        "actually", "fiilen", "bil-fiil", "bi'l-fi‘l", "bilfiil", "mutlaka-i âmme", "mutlaka",
        "بالفعل", "المطلقة العامة", "مطلقة",
    )),
]


_TR_COPULA_KEEP = {"kadir", "nadir", "bedir", "sedir", "çadır", "müdür", "ötür", "faktör"}


def _clean_term(raw: str) -> str:
    cleaned = re.sub(r"[\[\]\(\)\.,;:!?\"'«»]", " ", raw).strip()
    cleaned = re.sub(r"^(?:a|an|the|bir|olan|هو|هي)\s+", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\s+(?:dir|dır|dur|dür|tir|tır|tur|tür|olup|olduğu|değildir|degildir)$", "", cleaned, flags=re.IGNORECASE)
    # Strip attached Turkish predicative copula suffix (-dir/-dır/-dur/-dür/-tir/-tır/-tur/-tür) on last token
    toks = cleaned.split()
    if toks:
        last = toks[-1]
        low_last = last.casefold()
        if len(low_last) >= 6 and low_last not in _TR_COPULA_KEEP:
            m_suf = re.match(r"^(.{3,}?)(?:dir|dır|dur|dür|tir|tır|tur|tür)$", last, flags=re.IGNORECASE)
            if m_suf:
                toks[-1] = m_suf.group(1)
        cleaned = " ".join(toks)
    return re.sub(r"\s+", " ", cleaned).strip() or "Term"


def _detect_modality(text: str) -> tuple[str, str]:
    low = text.casefold()
    # Explicit compound & wasfi indicators (if simple + la-dawam/la-darura/surece appears)
    has_non_perp = any(k in low for k in ("not perpetually", "ama daima değil", "ama dâimâ değil", "dâimâ değil", "daima degil", "لا دائماً", "لا دائما", "lâ-devâm"))
    has_non_nec = any(k in low for k in ("not necessarily", "ama zorunlu değil", "zorunlu değil", "zarûrî değil", "لا بالضرورة", "لا ضرورة"))
    has_wasf_tr = any(k in low for k in ("sürece", "müddetçe", "vasfıyla", "şartıyla"))

    matched_id = "mutlaqa_amma"
    cleaned = text
    for mod_id, markers in _MODALITY_PATTERNS:
        found_match = False
        for mk in markers:
            m = re.search(re.escape(mk), text, flags=re.IGNORECASE)
            if m is not None:
                matched_id = mod_id
                cleaned = (text[:m.start()] + " " + text[m.end():]).strip()
                found_match = True
                break
        if found_match:
            break

    # Promote simple base to wasfī / compound if indicators detected
    if has_wasf_tr:
        if matched_id == "daruriyya_mutlaqa":
            matched_id = "mashruta_amma"
        elif matched_id == "daima_mutlaqa":
            matched_id = "urfiyya_amma"

    if has_non_perp:
        if matched_id == "mashruta_amma":
            matched_id = "mashruta_khassa"
        elif matched_id == "urfiyya_amma":
            matched_id = "urfiyya_khassa"
        elif matched_id == "waqtiyya_mutlaqa":
            matched_id = "waqtiyya"
        elif matched_id == "muntashira_mutlaqa":
            matched_id = "muntashira"
        elif matched_id == "mutlaqa_amma":
            matched_id = "wujudiyya_la_daima"
    elif has_non_nec:
        if matched_id == "mumkina_amma":
            matched_id = "mumkina_khassa"
        elif matched_id == "mutlaqa_amma":
            matched_id = "wujudiyya_la_daruriyya"

    for phrase in (
        "not perpetually", "not necessarily", "ama daima değil", "ama dâimâ değil",
        "dâimâ değil", "daima degil", "ama zorunlu değil", "zorunlu değil",
        "zarûrî değil", "لا دائماً", "لا دائما", "لا بالضرورة", "while described",
    ):
        cleaned = re.sub(re.escape(phrase), " ", cleaned, flags=re.IGNORECASE)
    return matched_id, re.sub(r"\s+", " ", cleaned).strip()


class ArgumentParser:
    """Parses Arabic, Ottoman/Turkish, and English categorical modal propositions and multi-premise arguments."""

    def parse_proposition(self, sentence: str) -> Proposition:
        s_orig = sentence.strip()
        if not s_orig:
            raise ValueError("Empty proposition sentence")

        mod_id, s = _detect_modality(s_orig)
        low = s.lower()

        # Detect Form & split Subject / Predicate
        # 1. Arabic patterns
        if s.startswith("كل ") or " كل " in s:
            body = re.sub(r"^كل\s+", "", s).strip()
            parts = re.split(r"\s+(?:هو|هي|يكون)\s+", body, maxsplit=1)
            if len(parts) == 2:
                return Proposition.make(_clean_term(parts[0]), _clean_term(parts[1]), Form.A, mod_id)
            toks = body.split()
            if len(toks) >= 2:
                return Proposition.make(_clean_term(toks[0]), _clean_term(" ".join(toks[1:])), Form.A, mod_id)

        if s.startswith("لا شيء من ") or s.startswith("لا شيئ من "):
            body = re.sub(r"^لا\s+شي[ءئ]\s+من\s+", "", s).strip()
            parts = re.split(r"\s+بـ?|\s+ليس\s+بـ?", body, maxsplit=1)
            if len(parts) == 2:
                return Proposition.make(_clean_term(parts[0]), _clean_term(parts[1]), Form.E, mod_id)

        if s.startswith("بعض "):
            body = re.sub(r"^بعض\s+", "", s).strip()
            if "ليس" in body:
                parts = re.split(r"\s+ليس\s+بـ?|\s+ليس\s+", body, maxsplit=1)
                if len(parts) == 2:
                    return Proposition.make(_clean_term(parts[0]), _clean_term(parts[1]), Form.O, mod_id)
            parts = re.split(r"\s+(?:هو|هي)\s+", body, maxsplit=1)
            if len(parts) == 2:
                return Proposition.make(_clean_term(parts[0]), _clean_term(parts[1]), Form.I, mod_id)
            toks = body.split()
            if len(toks) >= 2:
                return Proposition.make(_clean_term(toks[0]), _clean_term(" ".join(toks[1:])), Form.I, mod_id)

        # 2. Turkish patterns
        m_tr = re.match(r"^(her|bütün|butun|hiçbir|hicbir|bazı|bazi)\s+(.+)$", s, flags=re.IGNORECASE)
        if m_tr:
            qword = m_tr.group(1).lower()
            rest = m_tr.group(2).strip()
            is_neg = ("değildir" in rest.lower()) or ("degildir" in rest.lower()) or qword in ("hiçbir", "hicbir")
            rest_clean = re.sub(r"\s*(?:değildir|degildir)\.?\s*$", "", rest, flags=re.IGNORECASE).strip()
            if "," in rest_clean:
                subj_raw, pred_raw = rest_clean.split(",", 1)
            else:
                parts = re.split(r"\s+(?:is|olan)\s+", rest_clean, maxsplit=1, flags=re.IGNORECASE)
                if len(parts) == 2:
                    subj_raw, pred_raw = parts
                else:
                    toks = rest_clean.split()
                    subj_raw = toks[0] if toks else "S"
                    pred_raw = " ".join(toks[1:]) if len(toks) > 1 else "P"
            if qword in ("her", "bütün", "butun"):
                form = Form.E if is_neg else Form.A
            elif qword in ("hiçbir", "hicbir"):
                form = Form.E
            else:
                form = Form.O if is_neg else Form.I
            return Proposition.make(_clean_term(subj_raw), _clean_term(pred_raw), form, mod_id)

        # 3. English patterns
        m_en = re.match(r"^(every|all|no|some)\s+(.+?)\s+(?:is|are)\s+(not\s+)?(.+)$", s, flags=re.IGNORECASE)
        if m_en:
            qword = m_en.group(1).lower()
            subj_raw = m_en.group(2)
            has_not = m_en.group(3) is not None
            pred_raw = m_en.group(4)
            if qword in ("every", "all"):
                form = Form.E if has_not else Form.A
            elif qword == "no":
                form = Form.E
            else:
                form = Form.O if has_not else Form.I
            return Proposition.make(_clean_term(subj_raw), _clean_term(pred_raw), form, mod_id)

        raise ValueError(f"Could not parse categorical modal proposition: {sentence!r}")

    def analyze_text(self, text: str, school: str = LogicSchool.SHAMSIYYA_GELENBEVI.value) -> dict:
        """Parse 1, 2, or 3+ sentences and run immediate inference, 2-premise Qiyās, or Chain Prover."""
        raw_lines = [ln.strip() for ln in re.split(r"[\n;\.]+", text) if ln.strip()]
        if not raw_lines:
            raise ValueError("No propositions found in input text.")

        target: Proposition | None = None
        premises: list[Proposition] = []
        for idx, line in enumerate(raw_lines):
            m_conc = re.match(
                r"^(?:therefore|thus|so|o\s+halde|öyleyse|oyleyse|demek\s+ki|dolayısıyla|dolayisiyla|sonuç\s+olarak|netice|إذن|فالنتيجة)\s*[:,-]?\s*(.+)$",
                line,
                flags=re.IGNORECASE,
            )
            if m_conc and idx == len(raw_lines) - 1 and len(raw_lines) >= 2:
                target = self.parse_proposition(m_conc.group(1))
            else:
                premises.append(self.parse_proposition(line))

        if len(premises) == 1 and target is None:
            imm = ImmediateInferenceEngine()
            p = premises[0]
            return {
                "mode": "immediate",
                "parsed_premises": [p.as_dict()],
                "tanaqud": imm.contradict(p).as_dict(),
                "aks_mustawi": imm.convert_simple(p).as_dict(),
                "aks_naqid": imm.convert_contraposition(p).as_dict(),
            }

        if len(premises) == 2:
            p1, p2 = premises
            fig = _detect_figure(p1, p2)
            if fig is None:
                fig_rev = _detect_figure(p2, p1)
                if fig_rev is not None:
                    p1, p2, fig = p2, p1, fig_rev
            if fig is None:
                raise ValueError("The two parsed propositions do not share a valid syllogistic middle term.")
            eng = QiyasEngine(school=school)
            syl = Syllogism(fig, p1, p2)
            res = eng.evaluate(syl)
            out = res.as_dict()
            out["mode"] = "syllogism"
            out["parsed_premises"] = [p1.as_dict(), p2.as_dict()]
            out["repairs"] = eng.suggest_repairs(syl) if not res.is_productive else []
            return out

        prover = QiyasMurakkabProver(QiyasEngine(school=school))
        if target is None and len(premises) >= 3:
            # Infer natural chain target from first premise subject to last premise predicate if chain aligns
            target = Proposition.make(premises[0].subject, premises[-1].predicate, Form.A, "mutlaqa_amma")
        chain_res = prover.prove(premises, target, max_depth=5)
        out = chain_res.as_dict()
        out["mode"] = "chain"
        out["parsed_premises"] = [p.as_dict() for p in premises]
        return out


def get_parser_samples() -> list[dict[str, str]]:
    return [
        {
            "lang": "tr",
            "title": "Türkçe: Modern İfade ile İhtilât (Zarûriyye + Vücûdiyye-i Lâ-Zarûriyye)",
            "text": "Her insan zorunlu olarak canlıdır;\nher canlı fiilen ama zorunlu değil hareket eder;\no halde her insan hareket eder",
        },
        {
            "lang": "tr",
            "title": "Türkçe: Şekl-i Evvel (Mutlaka-i Âmme + Zarûriyye)",
            "text": "Her İnsan, Kâtib'dir bilfiil.\nHer Kâtib, Nâtık'dır bil-zarûre.",
        },
        {
            "lang": "tr",
            "title": "Türkçe: 3 Öncüllü Mürekkeb Kıyâs Zinciri",
            "text": "Her insan zorunlu olarak düşünen.\nHer düşünen daima canlıdır.\nHer canlı fiilen cisimdir.\nO halde: Her insan cisimdir.",
        },
        {
            "lang": "tr",
            "title": "Türkçe: Akîm / Mugâlataya Açık Kıyâs (2. Şekil Mûcebeteyn)",
            "text": "Her taş cisimdir.\nHer insan cisimdir.\nO halde: Her taş insandır.",
        },
        {
            "lang": "en",
            "title": "English: Gelenbevî Figure 1 (Mutlaqa + Daruriyya)",
            "text": "Every human is actually a writer.\nEvery writer is necessarily rational.",
        },
        {
            "lang": "ar",
            "title": "Arabic: الشكل الأول (مطلقة عامة + ضرورية)",
            "text": "كل إنسان هو كاتب بالفعل.\nكل كاتب هو ناطق بالضرورة.",
        },
        {
            "lang": "en",
            "title": "English: 3-Premise Chain (Qiyās Murakkab)",
            "text": "Every human is necessarily rational.\nEvery rational is perpetually animal.\nEvery animal is actually body.\nTherefore: Every human is actually body.",
        },
    ]
