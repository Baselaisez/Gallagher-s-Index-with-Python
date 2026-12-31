"""What no rule builds: the hamzated and doubly-weak verbs' heard forms, each with its book line (v371-P, round 2).

The page's ``SJ_HEARD_X`` row for row (generated once from prototype/reader.html; keep the two in step — the check «v371-P — the
conjugator's twins agree» compares every cell built through these rows).  ``amr`` replaces the rule's imperative; ``alt`` are recited
variants beside it; ``viii`` is a (pattern, replacement) the page applies to Form VIII; ``raa`` marks رَأَى (ʿIzzī L312–L319).
"""

from typing import Any, Mapping

HEARD_X: Mapping[str, Mapping[str, Any]] = {
    "ءخذ": { "amr": "خُذْ", "viii": ["ءْت", "تّ"], "line": "ʿIzzī L293 «وَحُذِفَتِ الْهَمْزَةُ فِي خُذْ وَكُلْ وَمُرْ عَلَى غَيْرِ الْقِيَاسِ لِكَثْرَةِ الِاسْتِعْمَالِ»; اِتَّخَذَ — Marāḥ L543, L571 «وَإِدْغَامُ اِتَّخَذَ شَاذٌّ» (the rule's اِيتَخَذَ, ʿIzzī L327)" },
    "ءكل": { "amr": "كُلْ", "line": "ʿIzzī L293" },
    "ءمر": { "amr": "مُرْ", "wasl": "أْمُرْ", "line": "ʿIzzī L293–L294 «وَقَدْ يَجِيءُ مُرْ عَلَى الْأَصْلِ عِنْدَ الْوَصْلِ: وَأْمُرْ أَهْلَكَ بِالصَّلَاةِ»" },
    "سءل": { "alt": ["سَلْ"], "maziAlt": ["سَالَ"], "mudariAlt": ["يَسَالُ"], "line": "ʿIzzī L301 «وَيَجُوزُ بِالتَّخْفِيفِ: سَالَ يَسَالُ سَلْ»" },
    "ءتي": { "alt": ["تِ"], "line": "ʿIzzī L306–L307 «وَالْأَمْرُ مِنْهُ: اِيتِ. وَمِنْهُمْ مَنْ يَقُولُ: تِ، تَشْبِيهًا بِخُذْ»" },
    "ثءر": { "viii": ["ثْت", "ثّ"], "line": "Marāḥ L543 «وَيَجُوزُ الْإِدْغَامُ إِذَا وَقَعَ قَبْلَ تَاءِ الِافْتِعَالِ مِنْ حُرُوفِ اتثدذز …» — اِثَّأَرَ" },
    "حيي": { "maziAlt": ["حَيَّ", "حَيَّا", "حَيُّوا", "حَيِيُوا"], "sifa": "حَيٌّ", "line": "ʿIzzī L268–L270 «وَحَيَّ يَحْيَا حَيَاةً فَهُوَ حَيٌّ، وَحَيَّا وَحَيِيَا فَهُمَا حَيَّانِ، وَحَيُّوا وَحَيِيُوا … وَيَجُوزُ فِيهِ حَيُوا بِالتَّخْفِيفِ»; X: «اسْتَحَى يَسْتَحِي اسْتَحِ … لِكَثْرَةِ الِاسْتِعْمَالِ» (L275)" },
    "روي": { "sifa": "رَيَّانُ، وَامْرَأَةٌ رَيَّا", "line": "ʿIzzī L267 «وَرَوِيَ يَرْوَى رَيًّا … فَهُوَ رَيَّانُ، وَامْرَأَةٌ رَيَّا»" },
    "رءي": { "raa": True, "alt": ["اِرْأَ"], "rasm": ["اِرْءَ"], "line": "ʿIzzī L312–L316 «لٰكِنَّ الْعَرَبَ قَدِ اجْتَمَعَتْ عَلَى حَذْفِ الْهَمْزَةِ مِنْ مُضَارِعِهِ … اِرْءَ كَارْعَ، وَعَلَى الْحَذْفِ: رَ»" },
}
