# Book coverage — Lāmiyyat al-Afʿāl with Baḥraq's al-Sharḥ al-Kabīr (v371-S, 2026-12-10)

Source: `research/sources/lamiyyat-al-afal-bahraq-src.txt` — Shamela 133416 — ed. Muṣṭafā al-Naḥḥās (Kuwait University, Faculty of Arts, 1414/1993); the Shamela e-text («ترقيم الكتاب موافق للمطبوع»). Rights: to be checked by the owner.

Cut BY SCRIPT (`tools/ledger/lamiyya_common.py`): one entry per quote of the matn (verse or hemistich) in book order, the commentary's first
sentence after it as the RULING, the page as printed. Probes (`tools/ledger/lamiyya_probes.json`, our vowels, never shown) run the book's own
examples through the engines; `rule v371` = one of the rules this wave added (Lamiyya371: R1 the muḍāriʿ's ʿayn by class, R2 the maṣdar's qiyās,
R3 the مَفْعَلَة of abundance, R4 the past passive of the hollow verb and of فَاعَلَ).

**116 entries** (108 of the matn, 8 the commentator's own lines): **applied 63** (of them 7 only by a v371 rule) · **⚠ 2** · **open 29** · not automatable 22. Probes 174: pass 164, silent 8 (the shelf does not recite the root), contra 2.

| bāb | applied | ⚠ | open | n/a |
|---|---|---|---|---|
| مقدمة المؤلف | 0 | 0 | 0 | 5 |
| باب أبنية الفعل المجرد وتصاريفه | 22 | 0 | 8 | 3 |
| باب أبنية الفعل المزيد فيه | 12 | 1 | 2 | 2 |
| باب أبنية أسماء الفاعلين والمفعولين | 7 | 0 | 2 | 0 |
| باب أبنية المصادر | 10 | 1 | 10 | 7 |
| باب المفعل والمفعل | 12 | 0 | 7 | 5 |

## ⚠ — the engine or the shelf says otherwise than the book

- `lam:L625` (p. 141) «تدحرجت عذيط احلولى اسبطر توا ... لى مع تولى وخلبس سنبس اتصلا» — probe lam:L625#2 (mqr): engine «None»
- `lam:L1072` (p. 196) «... ... ... ... وفعلة عنهما قد ناب فاحتملا» — probe lam:L1072#2 (cells): engine «None»

## The shelf against R1 (the muḍāriʿ's ʿayn by the Lāmiyya's qiyās)

Every Form I verb the corpus recites: 824 of 835 agree (the bāb is the qiyās's first or an allowed one). The rest, for the hoca:

- ء ب ي — the shelf recites أَبَى يَأْبَى (bāb 3); the qiyās gives bāb 2 (lam:L211, kasr; transitive on the shelf: no)
- ح ج ج — the shelf recites حَجَّ يَحُجُّ (bāb 1); the qiyās gives bāb 2 (lam:L211, kasr; transitive on the shelf: no)
- م ر ر — the shelf recites مَرَّ يَمُرُّ (bāb 1); the qiyās gives bāb 2 (lam:L211, kasr; transitive on the shelf: no)
- خ ي ل — the shelf recites خَالَ يَخَالُ (bāb 3); the qiyās gives bāb 2 (lam:L211, kasr; transitive on the shelf: no)
- ك و د — the shelf recites كَادَ يَكَادُ (bāb 3); the qiyās gives bāb 1 (lam:L388, damm; transitive on the shelf: no)
- ه ب ب — the shelf recites هَبَّ يَهُبُّ (bāb 1); the qiyās gives bāb 2 (lam:L211, kasr; transitive on the shelf: no)
- ح ل ل — the shelf recites حَلَّ يَحُلُّ (bāb 1); the qiyās gives bāb 2 (lam:L211, kasr; transitive on the shelf: no)
- ك ر ر — the shelf recites كَرَّ يَكُرُّ (bāb 1); the qiyās gives bāb 2 (lam:L211, kasr; transitive on the shelf: no)
- خ ب ب — the shelf recites خَبَّ يَخُبُّ (bāb 1); the qiyās gives bāb 2 (lam:L211, kasr; transitive on the shelf: no)
- و ذ ر — the shelf recites وَذَرَ يَذَرُ (bāb 3); the qiyās gives bāb 2 (lam:L211, kasr; transitive on the shelf: yes)
- ع ي ف — the shelf recites عَافَ يَعَافُ (bāb 3); the qiyās gives bāb 2 (lam:L211, kasr; transitive on the shelf: no)

R2 (the maṣdar): 364 of 758 recited Form I maṣdars have the qiyās's shape — the others are heard (the book itself: «وما سوى ذاك مسموع»), or
the verb's transitivity is read wrongly (the shelf's entry names no ism mafʿūl), or its meaning moves it (a voice, an illness, a flight, a craft).

## Open — by bāb

- باب أبنية الفعل المجرد وتصاريفه (8): lam:L205, lam:L206, lam:L281, lam:L331, lam:L332, lam:L333, lam:L372, lam:L373
- باب أبنية الفعل المزيد فيه (2): lam:L669, lam:L689
- باب أبنية أسماء الفاعلين والمفعولين (2): lam:L860, lam:L871
- باب أبنية المصادر (10): lam:L930, lam:L939, lam:L942, lam:L943, lam:L944, lam:L1014, lam:L1049, lam:L1057, lam:L1090, lam:L1092
- باب المفعل والمفعل (7): lam:L1127, lam:L1132, lam:L1160, lam:L1161, lam:L1189, lam:L1203, lam:L1209

## Not automatable

- `lam:L263` — a report of rarity (the doubled transitive with kasr, the lāzim with ḍamm) — what is heard is the shelf's, not a rule's
- `lam:L416` — the mughālaba (فَاعَلَنِي فَفَعَلْتُهُ أَفْعُلُهُ) — the MEANING decides; Lamiyya371.qiyas names it in `unless`
- `lam:L417` — the mughālaba — the MEANING decides; Lamiyya371.qiyas names it in `unless`
- `lam:L747` — a dialect (the kasra of the muḍāriʿ's letter, taltala) — the engines build the standard form
- `lam:L821` — ishmām — a sound shade the letters do not write
- `lam:L975` — the verb of a VOICE takes فُعَال / فَعِيل — the meaning decides; Lamiyya371.masdar names it in `unless`
- `lam:L997` — the verb of an ILLNESS takes فُعَال — the meaning decides; named in `unless`
- `lam:L1000` — the verb of FLIGHT takes فِعَال — the meaning decides; named in `unless`
- `lam:L1005` — a CRAFT or an OFFICE takes فِعَالَة, a QUALITY فَعَالَة — the meaning decides; named in `unless`
- `lam:L1058` — heard maṣdars (تَفْعَال of كَثْرَة, فِعِّيلَى) — samāʿ, not qiyās
- `lam:L1059` — heard maṣdars (فِعِّيلَى, a substitute of تَفَاعُل) — samāʿ
- `lam:L1060` — heard (فَعْلَلَة's فِعْلِيلَة, «مستغنيا لا لزوما») — samāʿ
