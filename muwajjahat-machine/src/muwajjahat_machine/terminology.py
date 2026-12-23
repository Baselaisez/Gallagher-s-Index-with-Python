"""Trilingual terminology registry (Arabic, Ottoman/Turkish, English) for Islamic Logic."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class TrilingualLabel:
    """Represents a logical term across Arabic, Ottoman/Turkish, and English."""

    code: str
    ar: str
    tr: str
    en: str

    def as_dict(self) -> dict[str, str]:
        return {"code": self.code, "ar": self.ar, "tr": self.tr, "en": self.en}

    def format(self, lang: str = "all") -> str:
        if lang == "ar":
            return self.ar
        if lang == "tr":
            return self.tr
        if lang == "en":
            return self.en
        return f"{self.tr} / {self.ar} ({self.en})"


FORMS: dict[str, TrilingualLabel] = {
    "A": TrilingualLabel(
        code="A",
        ar="موجبة كلية",
        tr="Mûcebe-i Külliye",
        en="Universal Affirmative (Every S is P)",
    ),
    "E": TrilingualLabel(
        code="E",
        ar="سالبة كلية",
        tr="Sâlibe-i Külliye",
        en="Universal Negative (No S is P)",
    ),
    "I": TrilingualLabel(
        code="I",
        ar="موجبة جزئية",
        tr="Mûcebe-i Cüz'iyye",
        en="Particular Affirmative (Some S is P)",
    ),
    "O": TrilingualLabel(
        code="O",
        ar="سالبة جزئية",
        tr="Sâlibe-i Cüz'iyye",
        en="Particular Negative (Some S is not P)",
    ),
}

FIGURES: dict[int, TrilingualLabel] = {
    1: TrilingualLabel(
        code="F1",
        ar="الشكل الأول (حمل الأوسط على الأكبر وموضوعيته للأصغر)",
        tr="Şekl-i Evvel (M–P, S–M → S–P)",
        en="Figure 1 (Middle is subject in Major, predicate in Minor)",
    ),
    2: TrilingualLabel(
        code="F2",
        ar="الشكل الثاني (محمولية الأوسط فيهما)",
        tr="Şekl-i Sânî (P–M, S–M → S–P)",
        en="Figure 2 (Middle is predicate in both premises)",
    ),
    3: TrilingualLabel(
        code="F3",
        ar="الشكل الثالث (موضوعية الأوسط فيهما)",
        tr="Şekl-i Sâlis (M–P, M–S → S–P)",
        en="Figure 3 (Middle is subject in both premises)",
    ),
    4: TrilingualLabel(
        code="F4",
        ar="الشكل الرابع (عكس الأول)",
        tr="Şekl-i Râbi‘ (P–M, M–S → S–P)",
        en="Figure 4 (Middle is predicate in Major, subject in Minor)",
    ),
}

PROOF_METHODS: dict[str, TrilingualLabel] = {
    "direct": TrilingualLabel(
        code="direct",
        ar="بديهي الإنتاج (الشكل الأول)",
        tr="Bedîhî / Bizzat Müntic (Şekl-i Evvel)",
        en="Direct / Self-Evident (Figure 1)",
    ),
    "aks_kubra": TrilingualLabel(
        code="aks_kubra",
        ar="عكس الكبرى (الرد إلى الشكل الأول)",
        tr="Aks-i Kübrâ (Şekl-i Evvele İrcâ‘)",
        en="Simple Conversion of Major (Reduction to Fig. 1)",
    ),
    "aks_sughra": TrilingualLabel(
        code="aks_sughra",
        ar="عكس الصغرى (الرد إلى الشكل الأول)",
        tr="Aks-i Suğrâ (Şekl-i Evvele İrcâ‘)",
        en="Simple Conversion of Minor (Reduction to Fig. 1)",
    ),
    "aks_sughra_wa_tartib": TrilingualLabel(
        code="aks_sughra_wa_tartib",
        ar="عكس الصغرى وعكس الترتيب",
        tr="Aks-i Suğrâ ve Aks-i Tertîb",
        en="Conversion of Minor + Transposition of Premises",
    ),
    "aks_tartib": TrilingualLabel(
        code="aks_tartib",
        ar="عكس الترتيب وعكس النتيجة",
        tr="Aks-i Tertîb ve Aks-i Netîce",
        en="Transposition of Premises + Conversion of Conclusion",
    ),
    "aks_muqaddimatayn": TrilingualLabel(
        code="aks_muqaddimatayn",
        ar="عكس المقدمتين (الرد إلى الشكل الأول)",
        tr="Aks-i Mukaddimeteyn",
        en="Conversion of Both Premises (Reduction to Fig. 1)",
    ),
    "khulf": TrilingualLabel(
        code="khulf",
        ar="برهان الخلف (نقض النتيجة والتركيب مع الصادقة)",
        tr="Burhân-ı Hulf (Reductio ad Absurdum)",
        en="Reductio ad Absurdum (Burhān al-Khulf)",
    ),
    "iftirad": TrilingualLabel(
        code="iftirad",
        ar="طريق الافتراض (تعيين البعض)",
        tr="Tarîk-i İftirâz (Ecthesis)",
        en="Ecthesis (al-Iftirāḍ)",
    ),
    "iftirad_wa_aks": TrilingualLabel(
        code="iftirad_wa_aks",
        ar="الافتراض مع العكس",
        tr="İftirâz ve Aks",
        en="Ecthesis with Conversion",
    ),
    "sterile": TrilingualLabel(
        code="sterile",
        ar="عقيم (غير منتج)",
        tr="Akîm (Gayr-ı Müntic)",
        en="Sterile / Non-Productive",
    ),
}

OPERATIONS: dict[str, TrilingualLabel] = {
    "tanaqud": TrilingualLabel(
        code="tanaqud",
        ar="التناقض",
        tr="Tenâkuz",
        en="Contradiction",
    ),
    "aks_mustawi": TrilingualLabel(
        code="aks_mustawi",
        ar="العكس المستوي",
        tr="Aks-i Müstevî",
        en="Simple Conversion",
    ),
    "aks_naqid_muwafiq": TrilingualLabel(
        code="aks_naqid_muwafiq",
        ar="عكس النقيض الموافق (مذهب القدماء)",
        tr="Aks-i Nakîz-i Muvâfık (Kudemâ Mezhebi)",
        en="Contraposition (Ancient / Same Quality)",
    ),
    "aks_naqid_mukhalif": TrilingualLabel(
        code="aks_naqid_mukhalif",
        ar="عكس النقيض المخالف (مذهب المتأخرين)",
        tr="Aks-i Nakîz-i Muhâlif (Müteahhirîn Mezhebi)",
        en="Contraposition (Post-Classical / Opposite Quality)",
    ),
}

CLASSICAL_MOOD_NAMES: dict[tuple[int, str, str], str] = {
    # Figure 1
    (1, "A", "A"): "Barbara (الضرب الأول)",
    (1, "A", "E"): "Celarent (الضرب الثاني)",
    (1, "I", "A"): "Darii (الضرب الثالث)",
    (1, "I", "E"): "Ferio (الضرب الرابع)",
    # Figure 2
    (2, "A", "E"): "Cesare (الضرب الأول)",
    (2, "E", "A"): "Camestres (الضرب الثاني)",
    (2, "I", "E"): "Festino (الضرب الثالث)",
    (2, "O", "A"): "Baroco (الضرب الرابع)",
    # Figure 3
    (3, "A", "A"): "Darapti (الضرب الأول)",
    (3, "A", "E"): "Felapton (الضرب الثاني)",
    (3, "I", "A"): "Datisi (الضرب الثالث)",
    (3, "A", "I"): "Disamis (الضرب الرابع)",
    (3, "I", "E"): "Ferison (الضرب الخامس)",
    (3, "A", "O"): "Bocardo (الضرب السادس)",
    # Figure 4 (5 classical + 3 Muta'akhkhirin / Gelenbevi special moods)
    (4, "A", "A"): "Bamalip (الضرب الأول)",
    (4, "E", "A"): "Camenes (الضرب الثاني)",
    (4, "A", "I"): "Dimatis (الضرب الثالث)",
    (4, "A", "E"): "Fesapo (الضرب الرابع)",
    (4, "I", "E"): "Fresison (الضرب الخامس)",
    (4, "O", "A"): "Darb-ı Sâdis / Fesamo-Khassa (الضرب السادس عند المتأخرين - الصغرى خاصة)",
    (4, "A", "O"): "Darb-ı Sâbi‘ / Bardo-Khassa (الضرب السابع عند المتأخرين - الكبرى خاصة)",
    (4, "E", "I"): "Darb-ı Sâmin / Fresim-Khassa (الضرب الثامن عند المتأخرين - الصغرى خاصة)",
}
