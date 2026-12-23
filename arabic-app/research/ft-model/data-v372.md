# data-v372 — the classical iʿrāb corpora (v372-DATA)

Word-level iʿrāb labels read by a RULE parser from classical books — four of the Qurʾān, four of ḥadīth — for the app's own model (tools/ml/ft_data.py sources `iarab-quran`, `iarab-hadith`) and, for ḥadīth, a NEW LOCKED PROSE TEST (`content/eval/locked_hadith372.jsonl`, check «v372-H roles»). Every label is one statement of the author about one word, kept with its verbatim phrase and page. The labels are PARTIAL: these books speak of the hard words only; a word they do not speak of, a word with two analyses, and a word two books label differently carry no label. Built 2026-12-21 (worktree tmp/data372). **No LLM was used: the API key was refused (see below).**

## Sources

| book | author (d.) | Shamela | edition | pages read | statements read by rule |
|---|---|---|---|---|---|
| إعراب ثلاثين سورة | Ibn Khālawayh (370 H) | 13237 | Dār al-Kutub al-Miṣriyya 1360 / 1941 | 242 (whole) | 528 (471 one analysis) |
| مشكل إعراب القرآن | Makkī b. Abī Ṭālib (437 H) | 5538 | ed. Ḥātim al-Ḍāmin, al-Risāla, 2nd ed. 1405 | 795 (whole) | 235 (84) |
| التبيان في إعراب القرآن | al-ʿUkbarī (616 H) | 22928 | ed. ʿAlī M. al-Bijāwī, ʿĪsā al-Bābī al-Ḥalabī | 1,313 (whole) | 756 (444) |
| إعراب القرآن | al-Naḥḥās (338 H) | 23587 | notes ʿAbd al-Munʿim Khalīl Ibrāhīm, DKI 1421 | 1,417 (whole) | 623 (372) |
| إعراب ما يشكل من ألفاظ الحديث | al-ʿUkbarī (616 H) | 7001 | ed. ʿAbd al-Ḥamīd Hindāwī, al-Mukhtār 1420 / 1999 | 199 (419 ḥadīth units) | 23 |
| عقود الزبرجد على مسند أحمد | al-Suyūṭī (911 H) | 14299 | ed. Salmān al-Quḍāh, Dār al-Jīl 1414 / 1994 | 1,224 (1,279 units) | 285 |
| شواهد التوضيح والتصحيح | Ibn Mālik (672 H) | 98123 | ed. Ṭāhā Muḥsin, Ibn Taymiyya 1405 | 217 (67 units) | 7 |
| العدة في إعراب العمدة (added: the only word-by-word iʿrāb of a ḥadīth text) | Ibn Farḥūn (769 H) | 150600 | Maktab al-Hady, Dār al-Imām al-Bukhārī, Doha | 1,785 (417 ḥadīths) | 659 |
| الدر المصون — PILOT | al-Samīn al-Ḥalabī (756 H) | 9057 | ed. Aḥmad al-Kharrāṭ, Dār al-Qalam | 70 (the Fātiḥa) + 15 | 5 (1) |

Rights: the authors died 338–911 H — the ḥadīth / verse text and the authors' statements are public domain. What each modern edition adds — the footnotes (cut by the page reader: everything under the page's rule), inserted headings (dropped: they are the entries of Shamela's table of contents), square-bracket supplements (never read as a statement), verse locators (used as loci only) and, in ʿUqūd / the ʿUdda / the Tibyān, the vowelling — is the editor's: the editions' vowels are used only to CHECK a label (never as a label of their own, except the ending of a word whose stated office the vowel confirms). Shamela states no licence for its e-texts.

## Sizes

| corpus | split | rows | words | labelled words | noun offices |
|---|---|---|---|---|---|
| Qurʾān (iarab372_quran) | train | 813 verses | 12874 | 895 | 739 |
| Qurʾān (iarab372_quran) | dev | 185 verses | 2517 | 147 | 125 |
| Qurʾān (iarab372_quran) | retired | 178 verses | 3024 | 153 | 146 |
| ḥadīth (iarab372_hadith) | train | 454 items | 5888 | 591 | 452 |
| ḥadīth (iarab372_hadith) | dev | 45 items | 575 | 52 | 44 |
| ḥadīth — **LOCKED test** (locked_hadith372) | locked | 67 items (66 of 4–25 words) | 854 | 85 | 58 |

(v380, 23 Dec 2026) Seven labels the word itself refutes were taken off the two TRAIN files afterwards («مِنْ» called a noun six times, «وَهُوَ» a verb once): Qurʾān train 894 labelled
words, ḥadīth train 585. The tables here are the count of the day they were built.

Per source book (labelled words; the Qurʾān by the books that state the label, a word two books label counted for each):

| book | train | dev | retired / locked |
|---|---|---|---|
| khalawayh | 354 | 41 | 21 |
| makki | 51 | 14 | 17 |
| nahhas | 252 | 36 | 62 |
| shawahid | 4 | 0 | 0 items locked |
| tibyan | 285 | 65 | 71 |
| udda | 436 | 31 | 51 items locked |
| ukbari | 7 | 0 | 0 items locked |
| uqud | 144 | 21 | 16 items locked |

## Labels

| label | Qurʾān train | Qurʾān dev | Qurʾān retired | ḥadīth train | ḥadīth dev | ḥadīth locked |
|---|---|---|---|---|---|---|
| mubtada | 115 | 17 | 24 | 91 | 5 | 9 |
| khabar | 29 | 5 | 10 | 13 | 1 | 0 |
| fail | 30 | 1 | 1 | 21 | 2 | 5 |
| naib | 9 | 0 | 1 | 2 | 0 | 3 |
| maful | 93 | 24 | 16 | 96 | 7 | 16 |
| mutlaq | 15 | 2 | 4 | 6 | 0 | 1 |
| lah | 16 | 2 | 2 | 5 | 0 | 1 |
| maah | 1 | 0 | 0 | 0 | 0 | 0 |
| zarf | 62 | 13 | 14 | 55 | 11 | 7 |
| ismKana | 12 | 1 | 1 | 9 | 0 | 0 |
| khabarKana | 11 | 5 | 1 | 11 | 1 | 1 |
| ismInna | 8 | 2 | 0 | 7 | 1 | 1 |
| khabarInna | 5 | 0 | 0 | 5 | 0 | 1 |
| mudafIlayh | 35 | 4 | 2 | 20 | 3 | 1 |
| majrur | 59 | 4 | 5 | 0 | 0 | 0 |
| nat | 60 | 10 | 15 | 39 | 3 | 2 |
| atf | 48 | 1 | 9 | 13 | 0 | 2 |
| badal | 22 | 5 | 4 | 11 | 1 | 0 |
| hal | 81 | 20 | 29 | 21 | 2 | 3 |
| tamyiz | 21 | 8 | 5 | 22 | 7 | 4 |
| tawkid | 1 | 0 | 0 | 2 | 0 | 0 |
| munada | 4 | 0 | 1 | 1 | 0 | 0 |
| mustathna | 2 | 1 | 2 | 2 | 0 | 1 |
| verb | 112 | 10 | 5 | 47 | 4 | 6 |
| particle | 44 | 12 | 2 | 92 | 4 | 21 |

## The rare offices in the model's TRAINING data — before → after

Counts of role labels in the model's training rows (`tools/ml/ft_data.py build`; before = the manifest of v371 «data 2», kept as research/ft-model/ft_split-v371data2.json; the new sources' counts are after the builder's own wall, so slightly under the corpus tables above). The gain is small for maʿah, mustathnā, tawkīd and munādā — the classical books rarely leave these words with ONE unhedged analysis — and real for tamyīz, ḥāl and mafʿūl lahu:

| office | before (v371 sources) | + iarab-quran | + iarab-hadith | after |
|---|---|---|---|---|
| maah | 6 | 1 | 0 | 7 |
| mustathna | 118 | 2 | 2 | 122 |
| lah | 147 | 16 | 5 | 168 |
| tawkid | 216 | 1 | 2 | 219 |
| munada | 324 | 4 | 1 | 329 |
| tamyiz | 362 | 21 | 22 | 405 |
| hal | 1095 | 81 | 21 | 1197 |

## Where two books speak of the same Qurʾān word

| books | agree | disagree |
|---|---|---|
| khalawayh / nahhas | 7 | 0 |
| khalawayh / tibyan | 5 | 0 |
| makki / nahhas | 15 | 0 |
| makki / tibyan | 26 | 0 |
| nahhas / tibyan | 26 | 4 |

With the role corpus already in use (Shamela 86, a 2006 work): the classical label equals its label (or one it offers) on **985 of 1070** words both label (92.1 %).

### The disagreements between the classical books — for the teacher (4 words; none of them carries a label)

- **5:48** «وَمُهَيْمِناً» in «وَأَنْزَلْنا إِلَيْكَ الْكِتابَ بِالْحَقِّ مُصَدِّقاً لِما بَيْنَ يَدَيْهِ مِنَ الْكِتابِ » — tibyan (p. 441): hal — ««وَمُهَيْمِنًا» حَالٌ أَيْضًا» · nahhas (p. 265): atf — ««وَمُهَيْمِناً» عطف عليه»
- **6:138** «اِفْتِراءً» in «وَقالُوا هذِهِ أَنْعامٌ وَحَرْثٌ حِجْرٌ لا يَطْعَمُها إِلاّ مَنْ نَشاءُ بِزَعْمِهِمْ وَأَن» — tibyan (p. 542): mutlaq — ««افْتِرَاءً» مَنْصُوبٌ عَلَى الْمَصْدَرِ» · nahhas (p. 317): lah — ««افْتِراءً» مفعول من أجله ومصدر»
- **22:25** «الْعاكِفُ» in «إِنَّ الَّذِينَ كَفَرُوا وَيَصُدُّونَ عَنْ سَبِيلِ اللهِ وَالْمَسْجِدِ الْحَرامِ الَّذِي ج» — tibyan (p. 936): fail — ««الْعَاكِفُ» فَاعِلُ سَوَاءً» · nahhas (p. 656): nat — ««العاكف» لأنه نعت للناس»
- **112:4** «كُفُواً» in «وَلَمْ يَكُنْ لَهُ كُفُواً أَحَدٌ» — tibyan (p. 1310): hal — ««كُفُوًا» حَالٌ مِنْ أَحَدٍ» · nahhas (p. 1413): khabarKana — ««كفوا» خبر يكن و أحد اسم يكن»

## The wall of the ḥadīth sets

`content/eval/hadith372_wall.json`. Five consecutive words (letters only). 87 items were drawn LOCKED; 2 were dropped for five words shared with one of the owner's TEST records / passages (ids withheld), some more for a held-out set (13 in all tiers), 15 moved out to training (they share five words with the shelf, the owner's TRAIN records, the role corpus' TRAIN verses or a TRAIN item of this corpus — al-Suyūṭī copies al-ʿUkbarī, and one ḥadīth stands under two Companions), 8 DEV items likewise; **67 items stay locked** (66 of 4–25 words: the test), 85 graded words (58 noun offices), from the ʿUdda (51) and ʿUqūd (16). After the final rebuild of the open files: 0 of the 499 open items share a five-word window with the locked set (checked against the hashed windows, the locked file unopened). The owner's 45 TEST iʿrāb passages (research/owner-sentences/irab-300-2026-12-21.csv) wall both corpora by machine: Qurʾān — 85 statements dropped (the page of a TEST passage ± 1 in the same book, and that book's other statements on the same verse), 1 verse dropped whole; ḥadīth — 6 items. **Not covered:** the Tashkeela corpus (not on this machine; its TRAIN books hold these ḥadīths many times — the caveat of «v371-R» stands: no ḥadīth can be shown to be outside the vowelling prior's training text); `locked_vowel.jsonl` and `locked_roles371.jsonl` were not opened. A later training source is walled by `tools/ml/ft_iarab372.py locked_hit` (sha1 of each five-word window of the locked items).

## Hand check (by the agent, as a grammarian; the label is right when it is what the author states of THAT word in the base text's wording, in the app's conventions)

- **The reported 100:** 40 Qurʾān labels (drawn from the built train + dev files across the four books) — **2 wrong (5 %)**: a statement set on the last word of a quotation (al-Naḥḥās 55:11), and an office that belongs to another reading than Ḥafṣ (al-ʿUkbarī 40:35 «قلبٍ متكبرٍ»); 60 ḥadīth labels (open tiers, the third sample) — **6 wrong (10 %)**. Together **8 of 100**. Four of the six ḥadīth errors were mechanical families closed afterwards (an office on the word a jarr letter governs; «حرف الجر …» read as a particle label ×2; «مفعول القول»); the kind that remains — a statement about ANOTHER narration's wording or about an example sentence, set on the quoted wording — was 2 of 60 (≈ 3 %) and cannot be caught by rule.
- Before that: Ibn Khālawayh alone 36 of 36 right; ḥadīth sample 1 (60): 12 wrong, sample 2 (60): 5 wrong — each sample's families were fixed and a fresh sample drawn (so the samples are not one population; the last one is the figure).
- **The graded labels of the held-out ḥadīth tiers** («strong»: the word's own written vowel agrees with the office): every graded DEV label read — **1 wrong of 55 (1.8 %)** (an example sentence taken for ḥadīth text; that family was then closed). The locked set was built by the same code at that moment (commit 68acf66) and never looked at.
- Agreement with the role corpus in use (Shamela 86), where both label: Ibn Khālawayh 96.2 %, Makkī 89.7 %, al-ʿUkbarī 88.8 %, al-Naḥḥās 85.6 % before the builder's class gate; 985 of 1,070 = 92.1 % in the built corpus. Most of what differs is a real difference of view (نعت / بدل after a demonstrative, حال / مفعول, the Kufan wordings), not a misreading — see the disagreement list of the classical books among themselves above.

## LLM-assisted extraction — NOT RUN

`tools/eval/iarab372_llm.py` is written and committed (Message Batches, structured output, a cached instruction block, deterministic checks: the phrase stands in the source page, the word in the base text, the label in the label set, then the same gate as the rule labels; tokens and cost logged). `api.anthropic.com` answered **401 «invalid x-api-key»** for `QISSA_ANTHROPIC_API_KEY` twice (2026-12-21; no `.env.local` anywhere) — 0 tokens, 0 USD. So: no LLM label exists, and the measure «150 labels both produced» could not be made. What the LLM would add is large: the rule reader takes about 1 statement in 3–5 that a reader sees in the ḥadīth books (it reads only «word + office in the next words»).

## The sharḥ / ḥāshiya pilot

The owner's 255 TRAIN pointers (his iʿrāb passages) name the densest pages of eight works; the 90 pages that do not touch a TEST passage were fetched and the same statement reader run on them (scratch `out/pilot.txt`), plus al-Samīn's whole commentary on the Fātiḥa (70 pages) through the Qurʾān parser:

| work | pages | statements on a named word | of them one analysis |
|---|---|---|---|
| al-Samīn, al-Durr al-Maṣūn (Fātiḥa, 70 p.) | 70 | 5 | 1 |
| al-Samīn (pointer pages) | 15 | 3 | 1 |
| Abū Ḥayyān, al-Baḥr al-Muḥīṭ | 11 | 0 | 0 |
| al-Shihāb, Ḥāshiya ʿalā al-Bayḍāwī | 15 | 1 | 1 (wrong) |
| al-Qasṭallānī, Irshād al-Sārī | 14 | 1 | 1 |
| ʿAlī al-Qārī, Mirqāt | 10 | 1 | 1 |
| al-Kirmānī, al-Kawākib | 8 | 1 | 1 |
| Ibn ʿĀbidīn, Radd al-Muḥtār | 13 | 0 | 0 |
| Ibn Nujaym, al-Baḥr al-Rāʾiq | 4 | 0 | 0 |

**Finding:** on the pages the owner himself chose for their iʿrāb, a rule reader gets under 0.1 usable label a page from the sharḥs and ḥāshiyas (their iʿrāb is woven into argument: «أي … فيكون … على أنّ …», the lemma in the middle of a sentence). They are not a source for rules; they need the LLM path or the owner's own gold — which is what his 300 passages are. Do not scale the rule parser to them.

## Limits, said plainly

- **Volume is modest:** 1,195 Qurʾān words and about 730 ḥadīth words carry a label. The «mushkil» books hedge most of what they discuss (546 Qurʾān words have only hedged statements).
- **The locked ḥadīth test is small** (66 items, 85 graded words) and its gold was read by a parser with a measured error of about 2 % on its kind of label: ONE wrong word is below the 99.5 / 99.6 % floors copied from «v371-R roles». The coordinator weighs that at the first read; the coverage floor is unset.
- In the locked file the vowel check of a word with a joined pronoun («ـهُ», «ـكَ») read the pronoun's vowel, not the host's (fixed after the file was written, 5a4b827 →): such a word is graded there only when that vowel happened to agree — fewer graded words, not wrong ones.
- A diptote in jarr shows a fatḥa: the vowel gates read it as naṣb (a few right labels lost, a few wrong ones not caught).
- The ʿUdda's draw: the edition leaves many «الحديث …» headings bare, so the committed rule («the k-th heading») dealt GROUPS of 1–14 ḥadīths, each group whole in one tier (417 ḥadīths, 186 groups: 274 train / 51 dev / 92 locked).
- Qurʾān labels of the RETIRED sūras are a role development file only; they are no model source (those verses are the Qurʾān part of the locked vowelling set).
- The research/sources copies of the four ḥadīth books leave out every unit of the locked draw.

