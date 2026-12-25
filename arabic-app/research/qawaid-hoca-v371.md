# The Qawāʿid checker in the OOP core — the list for the hoca and the owner (v371-Q, 2026-12-10)

Made while `qissa_core/core_grammar/nahw/qawaid/` was written as the typed twin of the page's checker (`QawaidEngine`, `Qawaid368`, `Qawaid371` in
`prototype/reader.html`) and held to it at 0 disagreements (CLAUDE.md «v371-Q»). Three lists: **A** the citations — where each rule's citation
stands, and which could not be found verbatim in `research/sources/`; **B** the page behaviours the twin reproduces though they look wrong (two behind
the named switch `QawaidChecker(page_compat=False)`, the rest listed only); **C** the checker's false alarms on the shelf, each read, with the one that
touches a story's own wording. **Nothing here was changed in the page or in a story.** The twin copies every citation from the page character for
character (`page_tables.py`, generated); a wrong place below is the page's and is reproduced.

## A · The citations

How it was checked (scratch `…/scratchpad/v371/q/`, the scripts in PROGRESS.md): every quoted line «…» of every `cite` was searched (1) verbatim, with
its vowels, in every `research/sources/*.txt`; (2) by its letters only (the source files are mostly unvowelled); (3) at the place the cite names —
`Kāfiya 29:s6` is the shelf's own text, story `al-kafiya`, chapter 29, sentence s6 (`content/samples/…`), `Ibn ʿAqīl l. 8207` is that line of
`research/sources/sharh-ibn-aqil-src.txt`.

| what | count |
|---|---:|
| base rules of the audit (`QawaidEngine.RULES`, 20) | **no book line at all**: the page gives each rule its own Arabic statement and a grammar note, nothing else — the twin's `Citation.sources` is empty for them |
| the four checks from the feeders (`Qawaid371.CHECKS`): quoted lines | 10 — **all 10 verbatim** in `research/sources/` (Mughnī 8 in `mughni-al-labib-src.txt`, the Lāmiyya 2 in `lamiyyat-al-afal-bahraq-src.txt`), each with its printed page |
| excuses (51) and extra checks (5): cites in all | 87 |
| — a line quoted, verbatim with its vowels in `research/sources/` | 3 |
| — a line quoted, in `research/sources/` by its letters (the file is unvowelled) and verbatim at the shelf place the cite names | 30 |
| — a line quoted, by its letters only, at the named place or line (a vowel or a mark differs) | 4 |
| — a line quoted, in `research/sources/` by its letters, the cite names a ledger row (Qawāʿid m. Q…) and no shelf place | 2 |
| — a line quoted, **not in `research/sources/`**, verbatim at the shelf place (the Kāfiya's matn stands on the shelf, not as a source file) | 18 |
| — a place or a book named, **no line quoted** | 22 |
| — the page cites **its own rule or comment** (`QawaidEngine.RULES.…`, `QawaidEngine.audit § …`, `Nahw368…`, `Roles345…`), no book | 6 |
| — **not found where cited** | 2 |

### A1 · Not found where cited (the page's cite, reproduced)

- `munadaYa` — Ibn ʿAqīl l. 8207–8208 «الْمُنَادَى الْمُضَافُ إِلَى يَاءِ الْمُتَكَلِّمِ: وَاجْعَلْ مُنَادًى صَحَّ إِنْ يُضَفْ لِيَا كَعَبْدِ عَبْدِي عَبْدَ عَبْدَا عَبْدِيَا»
- `dualMudaf370` — Kāfiya 2:s9 «وَالْمُثَنَّى … وَتُحْذَفُ نُونُهُ بِالْإِضَافَةِ»

Read one by one:
- `dualMudaf370` «Kāfiya 2:s9 «وَالْمُثَنَّى … وَتُحْذَفُ نُونُهُ بِالْإِضَافَةِ»»: the shelf's al-kafiya 2:s9 is «وَالْعَامِلُ مَا بِهِ يَتَقَوَّمُ الْمَعْنَى الْمُقْتَضِي لِلْإِعْرَابِ». «وَتُحْذَفُ نُونُهُ بِالْإِضَافَةِ» stands at **al-kafiya 13:s9** and «وَالْمُثَنَّى» opens 2:s20: the place is wrong, the words are the book's.
- `munadaYa` «Ibn ʿAqīl l. 8207–8208 …»: the two lines are there; the source file prints «إن **يصف** ليا» (a misprint of the edition's text for «يُضَفْ») and the cite joins the heading and the verse with a colon. The words are the book's; not verbatim by one letter.
- `barred370` «Shudhūr ch. 50:s5 «امْتَنَعَ فِي النَّثْرِ: إِنْ تَقُمْ أَقُومُ»» is counted found: the shelf's sentence reads «وَمِنْ ثَمَّ امْتَنَعَ فِي النَّثْرِ إِنْ تَقُمْ أَقُومُ» — the cite adds a colon.
- `bare370` quotes «يَا سَعِيدُ كُرْز» (verbatim at Shudhūr 64:s4) and then the hoca list's own remark «وَلَمْ يُضْبَطْ آخِرُهُ», which is no book line (counted under «its own»).

### A2 · Rules with no book line of their own

The 20 base rules (above), and these 18 excuses / extra checks, whose cites name a place, a ledger row or the page's own rule without quoting a line:

- `fusedJarr` (excuse) — Kāfiya 29:s6 (الْبَاءُ وَاللَّامُ)
- `verbDoer` (excuse) — QawaidEngine.RULES.fail
- `atfMudaf` (excuse) — Kāfiya 46:s7
- `kanaNaat` (excuse) — Kāfiya 46:s7 (the naʿt follows) · QawaidEngine.audit § 4 «كَانَ مُتَرَدِّدًا: the ism is a hidden pronoun and the first noun is the khabar»
- `khamsaNun` (excuse) — QawaidEngine.RULES.afalKhamsa («تُنْصَبُ وَتُجْزَمُ بِحَذْفِ النُّونِ»)
- `encDamm` (excuse) — Shudhūr 8:s2 (the pronoun is built; its mīm takes the ḍamma before a quiescent)
- `jawabInna` (excuse) — Qawāʿid m. 63 (the clause after the answer's fāʾ) · Roles345.RULES.shartOff
- `maqul` (excuse) — Qawāʿid m. 49 (the clause said after a verb of saying)
- `mamnuFatha` (excuse) — QawaidEngine.RULES.mamnuJarr «الْمَمْنُوعُ مِنَ الصَّرْفِ يُجَرُّ بِالْفَتْحَةِ نِيَابَةً عَنِ الْكَسْرَةِ»
- `alamHead` (excuse) — QawaidEngine.audit § 2 («a name annexes nothing here») · Kāfiya 44:s9
- `jawabFa` (excuse) — Qawāʿid m. 63 (the clause after the answer's fāʾ)
- `maziNoIrab` (excuse) — QawaidEngine.audit § 3 («لَمَّا + mazi, أَنْ + mazi: no i'rab to keep»)
- `munadaDamm` (excuse) — QawaidEngine.RULES.munada
- `waqf` (excuse) — Nahw368.RULES.nounJazm
- `istifham` (excuse) — Kāfiya 22:s8 (the jazm of an answer needs a condition or a demand)
- `mamnuTanwin` (extra) — QawaidEngine.RULES.mamnuJarr
- `nunKept` (extra) — QawaidEngine.RULES.mudafHuruf
- `laJarr` (extra) — QawaidEngine.RULES.laJins

For the hoca: whether each of these should carry the book's line (the Kāfiya's and Iẓhār's places are named for most; `maMawsul370` names «Mughnī, «مَا» al-mawṣūla» with no page).

### A3 · Every cite, rule by rule

`A` verbatim in research/sources · `B` by letters there and verbatim at the shelf place · `B2` by letters at the place · `B3` by letters in research/sources (a ledger row) · `C` only on the shelf (verbatim at the place) · `ref` no line quoted · `own` the page's own rule · `E` not found where cited.

| rule | kind | found | the page's cite |
|---|---|---|---|
| `hikVerb` | excuse | B | Iẓhār 1:s9 (the noun's marks: «وَمِنْ خَوَاصِّهِ دُخُولُ التَّنْوِينِ وَحَرْفِ الْجَرِّ وَلَامِ التَّعْرِيفِ») |
| `hikVerb` | excuse | B | Shudhūr ch. 9:s1 «كَضَرَبَ وَضَرَبَكَ وَضَرَبَا» |
| `hikJoin` | excuse | C | Kāfiya 29:s6 «وَحُرُوفُ الْجَرِّ مِنْ وَإِلَى وَحَتَّى وَفِي وَالْبَاءُ وَاللَّامُ» |
| `hikNahw` | excuse | B | Kāfiya 13:s5 «نَحْوُ مُسْلِمُونَ وَمُسْلِمِينَ» |
| `hikNahw` | excuse | B | Kāfiya 1:s13 «كَزَيْدٌ قَائِمٌ» |
| `hikNahw` | excuse | B2 | Ibn ʿAqīl (bāb al-ḥikāya) l. 4428 «وَجَازَ رَفْعُهُمَا عَلَى الْحِكَايَةِ» |
| `naatMahki` | excuse | B | Kāfiya 39:s4 «مَا النَّافِيَةِ … مَا الْمَصْدَرِيَّةِ» |
| `naatMahki` | excuse | A | Shudhūr ch. 10:s1 «لَا النَّافِيَةِ لِلْجِنْسِ» |
| `atfFar` | excuse | C | Kāfiya 46:s7 «وَالتَّوَابِعُ كُلُّ ثَانٍ بِإِعْرَابِ سَابِقِهِ مِنْ جِهَةٍ وَاحِدَةٍ» |
| `kam` | excuse | C | Kāfiya 7:s5 «وَخَبَرِيَّةٌ فَيَكُونُ مُمَيِّزُهَا مُفْرَدًا أَوْ مَجْمُوعًا مَجْرُورًا نَحْوُ كَمْ رَجُلٍ عِنْدَكَ» |
| `munadaYa` | excuse | E | Ibn ʿAqīl l. 8207–8208 «الْمُنَادَى الْمُضَافُ إِلَى يَاءِ الْمُتَكَلِّمِ: وَاجْعَلْ مُنَادًى صَحَّ إِنْ يُضَفْ لِيَا كَعَبْدِ عَبْدِي عَبْدَ عَبْدَا عَبْدِيَا» |
| `munadaYa` | excuse | B | Marāḥ 15:s4 «يَا غُلَامِيَ يَا غُلَامَا» |
| `manqus` | excuse | B | Shudhūr 7:s1 «وَالضَّمَّةُ وَالْكَسْرَةُ فِي نَحْوِ الْقَاضِي» |
| `manqus` | excuse | C | Kāfiya 13:s6 «وَتُحْذَفُ يَاءُ الْمَنْقُوصِ» |
| `mudafHead` | excuse | C | Kāfiya 46:s6 «وَالْمَجْرُورَاتُ مَا اشْتَمَلَ عَلَى عَلَمِ الْمُضَافِ إِلَيْهِ» |
| `mudafHead` | excuse | B | Kāfiya 19:s9 «زَيْدٌ أَفْضَلُ النَّاسِ» |
| `fusedJarr` | excuse | ref | Kāfiya 29:s6 (الْبَاءُ وَاللَّامُ) |
| `qasam` | excuse | B3 | Qawāʿid m. Q400 «وَوَاوَيْنِ يَنْجَرُّ مَا بَعْدَهُمَا، وَهُمَا: وَاوُ الْقَسَمِ … وَوَاوُ رُبَّ» |
| `ibn` | excuse | C | Kāfiya 44:s9 «الْعَلَمِ الْمَوْصُوفِ بِابْنٍ مُضَافٍ إِلَى عَلَمٍ آخَرَ نَحْوُ جَاءَنِي زَيْدُ بْنُ عَمْرٍو» |
| `murakkab` | excuse | B | Shudhūr ch. 9:s3 «مَا رُكِّبَ مِنَ الْأَعْدَادِ وَالظُّرُوفِ وَالْأَحْوَالِ … صَبَاحَ مَسَاءَ … بَيْتَ بَيْتَ» |
| `murakkab` | excuse | A | Kāfiya 7:s2 «كَيْتَ كَيْتَ» |
| `verbDoer` | excuse | ref | QawaidEngine.RULES.fail |
| `zarfNasb` | excuse | B | Iẓhār 3:s2 «الْأَوَّلُ الْمَفْعُولُ فِيهِ فَإِنَّ حَذْفَ فِي مِنْهُ قِيَاسٌ» |
| `atfMudaf` | excuse | ref | Kāfiya 46:s7 |
| `khala` | excuse | C | Kāfiya 33:s7 «حَاشَا زَيْدًا خَلَا زَيْدًا عَدَا» |
| `hattaRaf` | excuse | B | Kāfiya 37:s5 «مَاتَ النَّاسُ حَتَّى الْأَنْبِيَاءُ» |
| `hattaRaf` | excuse | ref | Qawāʿid m. Q231 (حَتَّى الِابْتِدَائِيَّة) |
| `mudhRaf` | excuse | B | Kāfiya 7:s16 «مُذْ يَوْمُ الْجُمُعَةِ» |
| `kanaNaat` | excuse | ref | Kāfiya 46:s7 (the naʿt follows) |
| `kanaNaat` | excuse | own | QawaidEngine.audit § 4 «كَانَ مُتَرَدِّدًا: the ism is a hidden pronoun and the first noun is the khabar» |
| `idhan` | excuse | C | Kāfiya 21:s6 «وَإِذَنْ تَنْصِبُ بِشَرْطَيْنِ … فَإِنْ فُقِدَ شَرْطٌ رُفِعَ» |
| `khamsaNun` | excuse | own | QawaidEngine.RULES.afalKhamsa («تُنْصَبُ وَتُجْزَمُ بِحَذْفِ النُّونِ») |
| `niswa` | excuse | B | Shudhūr 6:s2 «وَأَمَّا إِلَّا أَنْ يَعْفُونَ فَالْوَاوُ أَصْلٌ وَالْفِعْلُ مَبْنِيٌّ» |
| `niswa` | excuse | B | Shudhūr 8:s2 «السُّكُونُ وَهُوَ الْمُضَارِعُ الْمُتَّصِلُ بِنُونِ الْإِنَاثِ» |
| `encDamm` | excuse | ref | Shudhūr 8:s2 (the pronoun is built; its mīm takes the ḍamma before a quiescent) |
| `mukhaffafa` | excuse | C | Kāfiya 35:s6 «وَتُخَفَّفُ إِنَّ فَتَبْقَى إِنْ وَيَلْزَمُ خَبَرَهَا اللَّامُ» |
| `mukhaffafa` | excuse | A | Kāfiya 36:s1 «كَأَنْ ثَدْيَاهُ حُقَّانِ» |
| `mukhaffafa` | excuse | ref | Qawāʿid m. Q280 |
| `jawabInna` | excuse | ref | Qawāʿid m. 63 (the clause after the answer's fāʾ) |
| `jawabInna` | excuse | ref | Roles345.RULES.shartOff |
| `maqul` | excuse | ref | Qawāʿid m. 49 (the clause said after a verb of saying) |
| `mabniKasr` | excuse | C | Kāfiya 3:s4 «وَأَلْقَابُهُ الضَّمُّ نَحْوُ يَا زَيْدُ وَالْفَتْحُ نَحْوُ لَا أَحَدَ وَالْكَسْرُ نَحْوُ أَمْسِ» |
| `dualYa` | excuse | C | Kāfiya 2:s20 «وَالْمُثَنَّى … تُرْفَعُ بِالْأَلِفِ وَتُنْصَبُ وَتُجَرُّ بِالْيَاءِ» |
| `maZaida` | excuse | B3 | Qawāʿid m. (bāb 3, مَا: «وَزَائِدَة») |
| `maZaida` | excuse | B | ʿAntara 10:s5 «يَا شَاةَ مَا قَنَصٍ» |
| `mamnuFatha` | excuse | own | QawaidEngine.RULES.mamnuJarr «الْمَمْنُوعُ مِنَ الصَّرْفِ يُجَرُّ بِالْفَتْحَةِ نِيَابَةً عَنِ الْكَسْرَةِ» |
| `alamHead` | excuse | own | QawaidEngine.audit § 2 («a name annexes nothing here») |
| `alamHead` | excuse | ref | Kāfiya 44:s9 |
| `jazmHadhf` | excuse | C | Iẓhār 52:s5 «وَالْحَذْفُ ثَلَاثَةٌ حَذْفُ الْحَرَكَةِ نَحْوُ لَمْ يَضْرِبْ وَحَذْفُ الْآخِرِ» |
| `jazmHadhf` | excuse | ref | Iẓhār 54:s3 |
| `nasbAn` | excuse | C | Kāfiya 21:s2 «وَيُنْصَبُ بِأَنْ وَلَنْ وَكَيْ وَإِذَنْ» |
| `shartFrame` | excuse | ref | Kāfiya 22:s8 |
| `shartFrame` | excuse | B | Iẓhār 7:s7 «وَأَحَدَ عَشَرَ مِنْهَا تَجْزِمُ فِعْلَيْنِ» |
| `jawabRaf` | excuse | B | Iẓhār 43:s3 «وَإِنْ كَانَ الْأَوَّلُ مَاضِيًا وَالثَّانِي مُضَارِعًا جَازَ الْجَزْمُ وَالرَّفْعُ فِي الثَّانِي» |
| `jawabRaf` | excuse | B2 | Ibn ʿAqīl l. 8765 «وَبَعْدَ مَاضٍ رَفْعُكَ الْجَزَا حَسَنْ» |
| `jawabFa` | excuse | ref | Qawāʿid m. 63 (the clause after the answer's fāʾ) |
| `qasamJawab` | excuse | C | Kāfiya 42:s6 «وَالْقَسَمُ الْمُقَدَّرُ كَالْمَذْكُورِ نَحْوُ لَئِنْ أُخْرِجُوا لَا يَخْرُجُونَ» |
| `hikAmil` | excuse | C | Kāfiya 21:s3 «فَأَنْ تَنْصِبُ الْمُضَارِعَ» |
| `hikAmil` | excuse | C | Kāfiya 39:s5 «وَأَنْ تُزَادُ كَثِيرًا» |
| `maziNoIrab` | excuse | own | QawaidEngine.audit § 3 («لَمَّا + mazi, أَنْ + mazi: no i'rab to keep») |
| `munadaDamm` | excuse | ref | QawaidEngine.RULES.munada |
| `waqf` | excuse | ref | Nahw368.RULES.nounJazm |
| `istifham` | excuse | ref | Kāfiya 22:s8 (the jazm of an answer needs a condition or a demand) |
| `hikHarf370` | excuse | B | Shudhūr ch. 66:s1 «وَبِثُمَّ لِلْجَمْعِ وَالتَّرْتِيبِ» |
| `hikHarf370` | excuse | B | Shudhūr ch. 20:s1 «الْمُحَلَّى بِأَلِ الْعَهْدِيَّةِ» |
| `hikKaf370` | excuse | B | Kāfiya 1:s13 «كَزَيْدٌ قَائِمٌ» |
| `hikKaf370` | excuse | B | Shudhūr ch. 24:s2 «فَالْأَوَّلُ كَزَيْدٌ قَائِمٌ» |
| `hikKana370` | excuse | B | Shudhūr ch. 26:s4 «وَيَجِبُ حَذْفُ كَانَ وَحْدَهَا» |
| `hikKana370` | excuse | B2 | Iẓhār 1:s9 «وَمِنْ خَوَاصِّهِ … حَرْفُ الْجَرِّ» |
| `dualMudaf370` | excuse | E | Kāfiya 2:s9 «وَالْمُثَنَّى … وَتُحْذَفُ نُونُهُ بِالْإِضَافَةِ» |
| `dualMudaf370` | excuse | B2 | Shudhūr ch. 28:s3 «وَتَنْكِيرُ مَعْمُولَيْ لَا» |
| `dualMudaf370` | excuse | B | Shudhūr ch. 69:s5 «وَثِنْتَا حَنْظَلِ» |
| `naatJarr370` | excuse | C | Kāfiya 46:s7 «وَالتَّوَابِعُ كُلُّ ثَانٍ بِإِعْرَابِ سَابِقِهِ مِنْ جِهَةٍ وَاحِدَةٍ» |
| `naatJarr370` | excuse | B | Shudhūr ch. 49:s5 «وَلَا نَافٍ غَيْرِ لَا وَلَمْ» |
| `naatJarr370` | excuse | B | Shudhūr ch. 51:s2 «الْمُبْهَمُ الْمَعْنَى أَوِ النِّسْبَةِ» |
| `maMawsul370` | excuse | ref | Mughnī, «مَا» al-mawṣūla |
| `maMawsul370` | excuse | B | Shudhūr ch. 49:s4 «وَأَيٌّ بِحَسَبِ مَا تُضَافُ إِلَيْهِ» |
| `barred370` | excuse | B | Shudhūr ch. 50:s5 «امْتَنَعَ فِي النَّثْرِ: إِنْ تَقُمْ أَقُومُ» |
| `bare370` | excuse | C | Shudhūr ch. 64:s4 «يَا سَعِيدُ كُرْز» — the hoca's list: «وَلَمْ يُضْبَطْ آخِرُهُ» |
| `bare370` | excuse | own | Shudhūr ch. 64:s4 «يَا سَعِيدُ كُرْز» — the hoca's list: «وَلَمْ يُضْبَطْ آخِرُهُ» |
| `khamsaSeat` | extra | ref | QawaidEngine.RULES.khamsa |
| `khamsaSeat` | extra | B | Kāfiya 2:s17 «تُرْفَعُ بِالْوَاوِ وَتُنْصَبُ بِالْأَلِفِ وَتُجَرُّ بِالْيَاءِ» |
| `jazmNaqis` | extra | B | Iẓhār 52:s5 «وَحَذْفُ الْآخِرِ» |
| `jazmNaqis` | extra | B | Iẓhār 54:s3 «الْمُضَارِعُ الْمَذْكُورُ إِنْ كَانَ آخِرُهُ حَرْفَ عِلَّةٍ» |
| `mamnuTanwin` | extra | ref | QawaidEngine.RULES.mamnuJarr |
| `nunKept` | extra | ref | QawaidEngine.RULES.mudafHuruf |
| `laJarr` | extra | ref | QawaidEngine.RULES.laJins |
| `mudariOnly` | feeder | A | mughni p. 365 «حرف جزم لنفي الْمُضَارع» |
| `mudariOnly` | feeder | A | mughni p. 373 «حرف نصب وَنفي واستقبال» |
| `mudariOnly` | feeder | A | mughni p. 184 «السِّين المفردة حرف يخْتَص بالمضارع» |
| `mudariOnly` | feeder | A | mughni p. 185 «مرادفة للسين أَو أوسع مِنْهَا» |
| `qadFil` | feeder | A | mughni p. 227 «فمختصة بِالْفِعْلِ الْمُتَصَرف الخبري الْمُثبت الْمُجَرّد من جازم وناصب وحرف تَنْفِيس» |
| `halIjab` | feeder | A | mughni p. 457 «وَيمْتَنع هَل لم يقم» |
| `halIjab` | feeder | A | mughni p. 458 «أَنَّهَا لَا تدخل على الشَّرْط وَلَا على إِن وَلَا على اسْم بعده فعل فِي الِاخْتِيَار» |
| `halIjab` | feeder | A | mughni p. 456 «فَيمْتَنع نَحْو هَل زيدا ضربت» |
| `majhulAlif` | feeder | A | lamiyya p. 131 «ولا يكون الألف إلا ساكناً» |
| `majhulAlif` | feeder | A | lamiyya p. 158 «وما لِفَا نحو باع اجعل لثالث نحو اختار وانقاد كاختير الذي فضلا» |

## B · Page behaviours the twin reproduces

The twin is held to the page at 0 disagreements, so where the page's behaviour looks wrong the twin does the same. Two of them sit behind the named
switch — `QawaidChecker(page_compat=True)` is the default and reproduces the page; `page_compat=False` reads what the rule's own gate says (the
clause is marked `compat="shadda-stripped"`; unit test `test_the_named_page_behaviour_behind_the_switch`; `python3 tools/qawaid_agree.py DUMP --no-compat`
shows the effect). The others are listed only: they are not a difference between the two sides, and the page is the engines agent's to change.

**Behind the switch**

- **B1 · `murakkab` never sees the heavy nūn.** `Qawaid368.excuse`, the muḍāf-ilayh alarm: `(/نَّ$|نِّ$/.test(f) && /نَّ$|نِّ$/.test(this.F(p)))` — but `f` is
  `this.E(r)`, the word with its shadda already taken off, so the first half can never hold. The arm was written for a paradigm of emphatic
  forms recited in a row; that sentence is on the shelf and is one of its 45 false alarms: **marah-al-arwah 46:s1** «مُدَّنَّ مُدَّانِّ مُدُّنَّ **مُدِّنَّ**».
  With `page_compat=False` (the test on `F(r)`) the alarm is withdrawn — the shelf's false alarms 45 → 44, nothing else changes on 16,343 sentences.
  Fix in the page: test `this.F(r)` there.
- **B2 · `niswa` never sees «ـنَّ».** The same slip in the moods' cascade: `/[ْ]نَ$|نَّ$/.test(f)` on the shadda-less `f`; the excuse's own gate says «a muḍāriʿ
  in ـْنَ / ـنَّ». No sentence of the shelf, the seeds, the controls or the wrong sentences changes with the switch off (a verb with the nūn of emphasis
  is «built» for the case claim, so no alarm is raised on it to begin with).

**Listed only**

- **B3 · An engine rewrites a row while the audit reads the rows.** `QawaidEngine.ck` → `CaseEngine.claim` on a compound number →
  `AdadEngine.claim330` → `Murib.ruleOf` → `Murib._decide` → `DabtEngine.decide` runs on the analyzer's OWN rows (the `_decidePure` copy is not used on
  that road) and rewrites one: **al-sira-al-nabawiyya-nadwi 116:s2**, word 3 «أَبْعَدَ» — a verb with a past cell when the audit starts, a noun (v371-E4's
  «أَفْعَلَ on a fatḥa with no seat») from the moment section 12 asks the claim of word 14 «الِاثْنَتَيْ». So the sections before it read a verb and the rest a noun:
  the verdict depends on the order of the calls. Here the ledger is the same either way (the page's first ledger = its ledger on the settled rows —
  pinned in the smoke check: `rewritten_changed` = 0), and the twin audits the settled rows. The same rewrite made the existing check
  «v371-P — the case engine's twins agree» fail on the merged tree (1 of 100,414 claims); its tool now reads the claims on the settled rows.
  For the owner: an audit should not have its input rewritten by an engine it consults — `Murib.ruleOf` on that road should decide on a copy.
- **B4 · A clause that cannot be reached.** `Qawaid368.excuse`, a jarr with no governor: `if (this.verbish(rows, i, P) && !Q.isNoun(rows[i])) return "hikVerb"` —
  the alarm `jarrAmil` is only ever raised on a noun (`if (!this.isNoun(r) || r.pk) return`), so `!Q.isNoun(rows[i])` is never true. Reproduced as written
  (`HikVerb.no_governor`); it never fires on either side.
- **B5 · `mukhaffafa` cannot answer a condition alarm.** The clause is tried for `nasbVerb`, `afalKhamsa` and `shart`, and reads the governor from
  `c.by` — but the frame section of the audit writes its `shart` lines with no `by`, so for a `shart` alarm `g` is null and the excuse is skipped. Its
  gate describes exactly such a sentence («after the light إِنْ the lām fāriqa (لَمِنَ …) shows it is no condition»): **qisas-al-nabiyyin-4 5:s10**
  «وَإِنْ نَظُنُّكَ لَمِنَ الْكَاذِبِينَ» (Q 26:186) stays one of the shelf's false alarms for it.
- **B6 · `nunKept` takes a singular مَفْعُول for a sound plural.** The extra check reads «ـُونَ» at the end of a noun of five letters or more:
  **siyar-abu-hanifa-wa-al-mansur 1:s14** «فَكَيْفَ أَكُونُ مَأْمُونَ الْغَضَبِ» — «مَأْمُونَ» is the khabar of «أَكُونُ», annexed to «الْغَضَبِ», and its nūn is its last
  radical. New today.
- **B7 · The verbs of saying lack the speaker's forms.** `Murib.SAY334` holds «قال، قالت، قالوا، يقول، … قل، قولوا، نادى» but not «قُلْتُ / قُلْنَا / قُلْتَ»; the
  check «the object in rafʿ beside an attached doer» asks `subjEnc && !say`, so **tabaqat-abu-ghadira-al-dabbi 1:s6** «قُلْتُ ضَبِّيٌّ» (what is said) is an
  alarm. New today.
- **B8 · A guard nothing reaches.** Audit § 1 skips «مَا بَالُ» (wave 24m) only after `fused(r)` said yes — and since wave 135 `fused0` answers no for a
  bāʾ with its own fatḥa, so the guard is asked only for a miswritten «بِالُ». Harmless; reproduced.
- **B9 · A cite with the wrong place** — `dualMudaf370`, «Kāfiya 2:s9» for a line that stands at 13:s9 (A1). `page_tables.py` copies it as it is.

**What the 0 does not reach.** Of the review's 84 clauses, 80 withdrew an alarm at least once in the compared sentences (the shelf, the seeds, the
controls, 83 probes, 8,128 wrong sentences made from the shelf). Four never did on either side: `hikVerb` on a jarr with no governor (B4: it cannot),
`maqul` between a condition and its answer, `mudafHead` after an annexed dual, `shartFrame` for an answer whose condition is no verb. Those three are
ported by reading the page's code and by the census of its patterns (189 of the 200 regular expressions in the page's checker stand character for
character in the Python; the other 11 were read one by one: a set of rule names, an equality, a character class in another order). Of the twin's
statements, the ones no compared sentence runs are the handlers of an engine that throws (none threw) and four guards (B8, a missing row).

## C · The checker's false alarms on the shelf — 45 alarms in 43 of 8,128 authored sentences

The page's known figure was 39 of 7,830 before today's stories (v371-P); on the merged tree of today it is **45 of 8,128** — the twin counts the same 45,
on the same words. Six are new: five in today's new stories and chapters, one in an old story (silent this morning). Every
alarm was read against the story's own text and iʿrāb line. **None is a plain error of a story**; one touches a story's own wording (C2).

By cause: the checker's own misreading of a sound sentence 36 (ḥikāya and cited forms in the grammar and ṣarf texts, verse, a follower far from its head) · the case claim or the analyzer under it 4 · a page behaviour listed in B 4 · the story's wording 1.

### C1 · The 45, one by one

| sentence | rule | word | says → wants | cause |
|---|---|---|---|---|
| al-kafiya 14:s4 | `mudafIlayh` | نَحْوُ | raf → jarr | checker: «نَحْوُ» in rafʿ before the cited examples (ḥikāya); the chain took it for a muḍāf ilayh of «فَعَالِيلُ» |
| al-kafiya 17:s9 | `jarrAmil` | وَجْهِهِ | jarr → governor | checker: the book's own barred example «وَيَمْتَنِعُ … الْحَسَنُ وَجْهِهِ» (the lafẓī iḍāfa) |
| al-kafiya 26:s6 | `mudafIlayh` | حَرْفُ | raf → jarr | checker: «كَادَ» is named after «عَلَى»; «حَرْفُ» is the doer of «دَخَلَ» |
| al-kafiya 35:s6 | `shart` | وَيَلْزَمُ | raf → jazm | checker: the light «إِنْ» is NAMED («فَتَبْقَى إِنْ … وَبَيْنَ إِنِ النَّافِيَةِ»); twice in one sentence |
| al-kafiya 35:s6 | `shart` | يَجُوزُ | raf → jazm | checker: the light «إِنْ» is NAMED («فَتَبْقَى إِنْ … وَبَيْنَ إِنِ النَّافِيَةِ»); twice in one sentence |
| al-sira-al-nabawiyya-nadwi 108:s1 | `mudafIlayh` | الْحَبَشِيَّةُ | raf → jarr | checker: «بَرَكَةُ» is a name (badal of «أُمُّ أَيْمَنَ»), «الْحَبَشِيَّةُ» its naʿt |
| al-sira-al-nabawiyya-nadwi 124:s2 | `jarrAmil` | الْعَاصِ | jarr → governor | checker: «الْعَاصِ بْنُ وَائِلٍ»: the manqūṣ name written without its yāʾ, the doer — NEW today |
| al-usul-al-munifa 24:s21 | `mudafIlayh` | اهْتِمَامَهُمْ | nasb → jarr | checker: «مَا أَقَلَّ اهْتِمَامَهُمْ»: the wonder; the object in naṣb |
| fath-al-qustantiniyya 4:s4 | `jazm` | أَصْبَحَ | nasb → jazm | claim / analyzer: «فَلَمَّا أَصْبَحَ الرُّومُ»: لَمَّا of time before a māḍī — the claim reads «أَصْبَحَ» in naṣb |
| iqd-ismun-mushtaqqun-min-ismik 2:s19 | `jarr` | لِلِقَائِكَ | nasb → jarr | claim / analyzer: «لِلِقَائِكَ»: the claim reads naṣb on a word fused to «لِ» |
| izhar-al-asrar 1:s7 | `shart` | سَيَجِيءُ | raf → jazm | checker: «عَلَى مَا سَيَجِيءُ»: the relative «مَا», no condition |
| izhar-al-asrar 38:s3 | `jarrAmil` | غَيْرِ | jarr → governor | checker: «بَعْدَ إِلَّا غَيْرِ الصِّفَةِ»: the naʿt of the NAMED «إِلَّا» |
| izhar-al-asrar 56:s1 | `mudafIlayh` | اسْمَ | nasb → jarr | checker: «نَحْوُ قَدَمَ اسْمَ امْرَأَةٍ»: a cited diptote and its ḥāl |
| izhar-al-asrar 66:s4 | `mudafIlayh` | ظَرِيفَ | nasb → jarr | checker: «لَا رَجُلَ ظَرِيفَ»: the book's cited example |
| marah-al-arwah 10:s3 | `shart` | يَلْزَمَ | nasb → jazm | checker: «حَتَّى لَا يَلْزَمَ»: naṣb by «حَتَّى», read as a condition's verb |
| marah-al-arwah 13:s6 | `jarrAmil` | زَيْدٍ | jarr → governor | checker: the book's own barred form «فَلَا يُقَالُ مَرَرْتُ زَيْدٍ بِ» |
| marah-al-arwah 28:s6 | `jarr` | عَمَلُ | raf → jarr | checker: «أُعْطِيَ لِفَاءِ رُبَّ عَمَلُ رُبَّ»: «رُبَّ» named; «عَمَلُ» the deputy doer |
| marah-al-arwah 46:s1 | `mudafIlayh` | مُدِّنَّ | nasb → jarr | page (B): the paradigm of the heavy nūn «مُدَّنَّ مُدَّانِّ مُدُّنَّ مُدِّنَّ»: the excuse `murakkab` was written for it and never holds (B1) — with the switch off this alarm is gone |
| muallaqat-antara 2:s3 | `mudafIlayh` | حَاجَةَ | nasb → jarr | checker: «لِأَقْضِيَ حَاجَةَ الْمُتَلَوِّمِ»: the object of a verb fused to «لِ» |
| muallaqat-antara 8:s4 | `jarrAmil` | مُكَلَّمِ | jarr → governor | checker: verse: a naʿt far from its head, at the rhyme |
| muallaqat-antara 9:s6 | `jarrAmil` | هَتَّاكِ | jarr → governor | checker: verse: a naʿt in jarr across the hemistich |
| muallaqat-imri-al-qays 14:s2 | `mudafIlayh` | كَبِيرُ | raf → jarr | checker: verse: «كَبِيرُ أُنَاسٍ», the khabar of «كَأَنَّ», after a majrūr |
| muallaqat-labid 9:s5 | `jarrAmil` | كَسَابِ | jarr → governor | checker: «كَسَابِ»: a name built on kasra (فَعَالِ) that the lexicon holds |
| muallaqat-tarafa 3:s4 | `jarrAmil` | نَقِيِّ | jarr → governor | checker: verse: a naʿt in jarr far from its head |
| muallaqat-tarafa 7:s1 | `jarrAmil` | سَمْعِ | jarr → governor | checker: verse: «وَصَادِقَتَا سَمْعِ التَّوَجُّسِ»: the annexed dual |
| muallaqat-tarafa 8:s7 | `shart` | تَلْقَنِي | nasb → jazm | checker: «تَلْقَنِي»: majzūm by the dropped alif; the fatḥa is the qāf's own |
| muallaqat-tarafa 10:s5 | `jarrAmil` | الْمُتَوَرِّدِ | jarr → governor | checker: verse: the rhyme word, a naʿt in jarr |
| muallaqat-tarafa 16:s3 | `jarrAmil` | كَامْرِئٍ | jarr → governor | claim / analyzer: «كَامْرِئٍ»: the kāf fused to its noun is not seen as the governor — silent in this morning's list, and the story is not new: an engine change of today's rounds is the likely cause (not traced) |
| muallaqat-zuhayr 2:s1 | `jarrAmil` | أُمِّ | jarr → governor | checker: «أَمِنْ أُمِّ أَوْفَى»: «مِنْ» inside «أَمِنْ» |
| qisas-al-nabiyyin-1 19:s14 | `mudafIlayh` | إِنَاءَ | nasb → jarr | **story**: «نَفْقِدُ صُوَاعَ إِنَاءَ الْمَلِكِ»: see C2 |
| qisas-al-nabiyyin-4 5:s10 | `shart` | نَظُنُّكَ | raf → jazm | page (B): «وَإِنْ نَظُنُّكَ لَمِنَ الْكَاذِبِينَ» (Q 26:186): the light «إِنْ» with the lām fāriqa — exactly `mukhaffafa`'s gate, which a condition alarm never reaches (B5) |
| qisas-al-nabiyyin-4 45:s9 | `jarrAmil` | الْحِكْمَةِ | jarr → governor | checker: «وَلِهٰذِهِ الْحِكْمَةِ»: the badal of a demonstrative fused to «لِ» |
| qisas-al-nabiyyin-4 45:s10 | `jarrAmil` | غَيْرِ | jarr → governor | checker: «غَيْرِ الْمَغْضُوبِ عَلَيْهِمْ» (al-Fātiḥa): a badal / naʿt far from «الَّذِينَ» |
| shudhur-al-dhahab 51:s2 | `jarrAmil` | النِّسْبَةِ | jarr → governor | checker: «الْمُبْهَمُ الْمَعْنَى أَوِ النِّسْبَةِ»: a maʿṭūf on a muḍāf ilayh (the lafẓī iḍāfa) |
| siyar-abu-hanifa-wa-al-mansur 1:s14 | `mudafHuruf` (`nunKept`) | مَأْمُونَ | nun → no-nun | page (B): «أَكُونُ مَأْمُونَ الْغَضَبِ»: the extra check `nunKept` takes the singular مَفْعُول «مَأْمُونَ» (ـُونَ) for a sound plural that kept its nūn (B6) — NEW today |
| siyar-ibn-al-mubarak-wa-al-sufiyya 1:s3 | `mudafIlayh` | الطَّسْتَ | nasb → jarr | checker: «هَاتِ الطَّسْتَ»: the object of the amr «هَاتِ» — NEW today |
| tabaqat-abu-ghadira-al-dabbi 1:s6 | `maful` | ضَبِّيٌّ | raf → nasb | page (B): «قُلْتُ ضَبِّيٌّ»: what is said after «قُلْتُ»; `Murib.SAY334` holds «قَالَ / يَقُولُ / قُلْ …» but no «قُلْتُ / قُلْنَا» (B7) — NEW today |
| tabaqat-ibrahim-al-taymi-fi-al-sijn 1:s12 | `jazm` | أَصْبَحَ | nasb → jazm | claim / analyzer: «فَلَمَّا أَصْبَحَ قَالَ»: as fath-al-qustantiniyya 4:s4 — NEW today |
| tasrif-al-izzi 14:s20 | `jarr` | بِيعُنَّ | nasb → jarr | checker: the paradigm «بِيعَنَّ بِيعَانِّ بِيعُنَّ بِيعِنَّ»: forms opening on «بِ» read as a jarr letter |
| tasrif-al-izzi 14:s20 | `jarr` | بِيعِنَّ | nasb → jarr | checker: the paradigm «بِيعَنَّ بِيعَانِّ بِيعُنَّ بِيعِنَّ»: forms opening on «بِ» read as a jarr letter |
| tasrif-al-izzi 17:s17 | `jarrAmil` | اِيتِ | jarr → governor | checker: the cited amr «اِيتِ» |
| tasrif-al-izzi 17:s18 | `jarrAmil` | تِ | jarr → governor | checker: the cited amr «تِ» |
| tasrif-al-izzi 17:s21 | `jarrAmil` | اِيوِ | jarr → governor | checker: the cited amr «اِيوِ» |
| tasrif-al-izzi 17:s29 | `jarrAmil` | كَمَرْعِيٍّ | jarr → governor | checker: «كَمَرْعِيٍّ»: the kāf of tamthīl on a pattern word |
| tasrif-al-izzi 17:s30 | `jarrAmil` | مُرٍ | jarr → governor | checker: the paradigm «مُرٍ مُرِيَانِ مُرُونَ»: the manqūṣ in a list |

### C2 · The one that touches a story's wording — for the hoca

- **qisas-al-nabiyyin-1 19:s14** «قَالُوا نَفْقِدُ صُوَاعَ إِنَاءَ الْمَلِكِ وَلِمَنْ جَاءَ بِهِ حِمْلُ بَعِيرٍ». The checker: «إِنَاءَ» stands as the muḍāf ilayh of «صُوَاعَ» and
  is in naṣb. The story's iʿrāb line says it knowingly: «إِنَاءَ — بَدَلٌ مِنْ صُوَاعَ مَنْصُوبٌ بِالْفَتْحَةِ، وَهُوَ مُضَافٌ — تَفْسِيرُ الْمُؤَلِّفِ بَيْنَ قَوْسَيْنِ», and «صُوَاعَ … وَهُوَ مُضَافٌ».
  So the author's gloss «(إِنَاءَ)» is written into the sentence without its brackets, between a muḍāf and its muḍāf ilayh, and both words are
  said to be «مُضَافٌ» to the one «الْمَلِكِ». The Qurʾān's words are «نَفْقِدُ صُوَاعَ الْمَلِكِ» (12:72). For the hoca: keep the gloss in the token line
  (then the brackets should show, and the checker should skip a bracketed word), or move it to the note. Not edited.

### C3 · The six new alarms of today

- al-sira-al-nabawiyya-nadwi 124:s2 `jarrAmil` «الْعَاصِ» — «الْعَاصِ بْنُ وَائِلٍ»: the manqūṣ name written without its yāʾ, the doer
- muallaqat-tarafa 16:s3 `jarrAmil` «كَامْرِئٍ» — «كَامْرِئٍ»: the kāf fused to its noun is not seen as the governor — silent in this morning's list, and the story is not new: an engine change of today's rounds is the likely cause (not traced)
- siyar-abu-hanifa-wa-al-mansur 1:s14 `nunKept` «مَأْمُونَ» — «أَكُونُ مَأْمُونَ الْغَضَبِ»: the extra check `nunKept` takes the singular مَفْعُول «مَأْمُونَ» (ـُونَ) for a sound plural that kept its nūn (B6)
- siyar-ibn-al-mubarak-wa-al-sufiyya 1:s3 `mudafIlayh` «الطَّسْتَ» — «هَاتِ الطَّسْتَ»: the object of the amr «هَاتِ»
- tabaqat-abu-ghadira-al-dabbi 1:s6 `maful` «ضَبِّيٌّ» — «قُلْتُ ضَبِّيٌّ»: what is said after «قُلْتُ»; `Murib.SAY334` holds «قَالَ / يَقُولُ / قُلْ …» but no «قُلْتُ / قُلْنَا» (B7)
- tabaqat-ibrahim-al-taymi-fi-al-sijn 1:s12 `jazm` «أَصْبَحَ» — «فَلَمَّا أَصْبَحَ قَالَ»: as fath-al-qustantiniyya 4:s4

(Diffed against the v371-P list `…/scratchpad/v371/p/qw_after2.json`: the 39 of this morning are all still there, nothing left the list.)

### C4 · The five alarms the merged tree added (v371-K, 2026-12-10) — one regression, fixed at its cause

After v371-G's engine fixes were merged the count stood at **50 in 48 of 8,139 sentences**. The five above the pin, each read:

| sentence | rule | word | says → wants |
|---|---|---|---|
| al-kafiya 31:s2 «نَحْوُ لِلَّهِ لَا يُؤَخَّرُ الْأَجَلُ» | `mamnuJarr` | لِلَّهِ | kasra → fatha |
| aqaid-ahl-al-sunna 6:s1 «وَالتَّكْوِينُ صِفَةٌ لِلَّهِ تَعَالَى أَزَلِيَّةٌ» | `mamnuJarr` | لِلَّهِ | kasra → fatha |
| suwar-amirukum-faqir 2:s13 «إِنَّا لِلَّهِ وَإِنَّا إِلَيْهِ رَاجِعُونَ» | `mamnuJarr` | لِلَّهِ | kasra → fatha |
| wasiyyat-abi-hanifa-L2 3:s12 «وَأَخْلِصْ نِيَّتَكَ لِلَّهِ فِي كُلِّ عَمَلٍ» | `mamnuJarr` | لِلَّهِ | kasra → fatha |
| wasiyyat-abi-yusuf-L5 2:s11 «وَكُنْ لِلَّهِ فِي سِرِّكَ» | `mamnuJarr` | لِلَّهِ | kasra → fatha |

**Verdict: all five are one engine regression of v371-G, none a slip of a story, none a known kind on new sentences** (all five stories are
older than today). The base rule `mamnuJarr` asks `SignEngine.classify` a supposition — «were this kasra a fatḥa, would the word be a
diptote?» (`F(r).replace(/ِ$/, "َ")`, `kase: "jarr"`). v371-G's rule «a NAME certainly in jarr that wears a fatḥa is the diptote, though its
cause may be one the letters cannot show» (for بِطَرَسُوسَ / بِمَنْبِجَ) took that supposed fatḥa for a written one, so every name the rule
reaches — a noun in jarr on a plain kasra with no tanwīn, no visible article, no pronoun and no noun after it: in practice the Name behind its
lām — was called a diptote wanting its fatḥa. **Fix at the cause:** the checker marks its question `supposed371: true`, and SignEngine's
written-fatḥa rule does not fire on a supposed one (page and both twins: `nahw/sign.py`, `qawaid/checks.py`); a cause MamnuEngine knows still
bars the word, so the seeds «مَرَرْتُ بِأَحْمَدِ» / «مَرَرْتُ بِمَسَاجِدٍ» are caught as before. **Controls** (in `Qawaid371.CONTROLS`, 37 controls
now): «إِنَّا لِلَّهِ وَإِنَّا إِلَيْهِ رَاجِعُونَ», «لِلَّهِ لَا يُؤَخَّرُ الْأَجَلُ» (the Kāfiya's own example) — both alarmed before the fix and are silent
after it. v371-G's own controls (بِطَرَسُوسَ، بِمَنْبِجَ، لِعُقْبَةَ in the sign audit) are untouched: SignEngine.audit never supposes.

**Measured after the fix:** 45 alarms in 43 of 8,139 sentences — the same 45 as C1, word for word (diffed against the v371-Q list
`…/scratchpad/v371/q/fa.json`); the twins 0 disagreements. The pin is 45 / 8,139 (was 45 / 8,128: the measured fraction, never looser).
