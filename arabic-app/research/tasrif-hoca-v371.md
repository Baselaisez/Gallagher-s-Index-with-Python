# The conjugator's twin — where the page departs from the ṣarf books (v371-P, round 2, 2026-12-10)

For the engines agent (who fixes the page) and for the hoca (who decides).

The Python twin of the page's paradigm generator is `qissa_core/core_grammar/sarf/tasrif/`. The check «v371-P — the conjugator's twins
agree» shows it agrees with the page on every cell: 31,178 (root, form, bāb) items, 1.77 M cells, 0 disagreements. It does NOT fix the page
silently. Where the page's output is not the books' form, the Python class reproduces the page by default (`page_compat=True`) and writes
the book's form when asked (`page_compat=False`). Each place is listed below with the book's form and line. Status: pending review.

## A · Page errors against the books (the Python class has `page_compat`)

| # | where in the page | the page builds | the book's form | book, line | Python |
|---|---|---|---|---|---|
| 1 | `sjMajhul0`, the passive muḍāriʿ of a hollow verb (and of IV / X hollow); recognition reads it (`paradigmBares136`), and `Lamiyya371.majhul` passes it through | يَبِيعُ → يُبِيَعُ · يَقُولُ → يُقُوَلُ · يُقِيمُ → يُقِيَمُ | يُبَاعُ · يُقَالُ · يُقَامُ — the long vowel of the ʿayn becomes the alif of the fatḥa | Maqṣūd L865 «مضارع مجهول؛ يُقَالُ يُقَالَانِ يُقَالُونَ …»; ʿIzzī L134 «وَيُقَالُ لَهُ الْأَصَمُّ» | `PassiveVowelRule(page_compat=False)` |
| 2 | `sjMajhul0`, the passive māḍī of a nāqiṣ | رَمَى → رُمِى · دَعَا → دُعِا | رُمِيَ · دُعِيَ | Maqṣūd L902 «ماضى مجهول؛ غُزِيَ غُزِيَا غُزُوا …» | `PassiveVowelRule(page_compat=False)` |
| 3 | `Lamiyya371.mafala` (R3) of a doubled root | حبب → مَحْبَبَةٌ | مَحَبَّةٌ (the idghām of the twin) | Lāmiyya lam:L1129 «مظلمة مطلع المجمع محمدة ... مذمة منسك مضنة البخلا» (مَذَمَّة، مَضَنَّة), printed p. 204 | `MafalaBuilder(page_compat=False)` |

**Status (v371-E3, 2026-12-10): rows 1–3 fixed in what the page draws** — `sjMajhulBook371` / `sjMajhulDraw371` in `Lamiyya371.majhul` and
`MaqsudEngine.recite` (augmented doors), the idghām in `Lamiyya371.mafala`; the Python twin in step (`HollowPassive` reads
`PassiveVowelRule(page_compat=False)`, `MafalaBuilder()` defaults to the book). Recognition (`sjMajhul` → `paradigmBares136` and the
derived-passive matcher) is unchanged: a trial left DEV identical but cost the shelf's Dabt audit one word (the bare «تلي» of تُلِيَ read
«تَالِي الْجَوَابِ» as a passive) — CLAUDE.md «v371-E3».

Rows 1 and 2 are not what the Sarf lab draws. For Form I the lab draws the Maqṣūd's own recitation (`MaqsudEngine.majhul`: قِيلَ يُقَالُ،
رُمِيَ يُرْمَى). Both rows come from the vowel rule that recognition and `Lamiyya371.majhul` use, so the wrong form reaches the recognition
indexes (a learner who types «يُبِيَعُ» is read as if it were a word). When fixing the page: keep recognition's index unchanged first (CLAUDE.md
«v371-S»: wiring a builder into `sjMajhul` once moved the locked vowelling floor), and measure before landing.

## B · Places where the books allow more than the page builds (not errors; for the hoca)

| # | the page | the books | line |
|---|---|---|---|
| 4 | Form VIII of a ذ-initial root: اِذَّخَرَ، اِذَّكَرَ only | «اذّكر» may also be «ادّكر» and «اذدكر» (Zuhayr's text on the shelf has اِدَّخَرَ) | Marāḥ L549; ʿIzzī L105 gives اذّكر |
| 5 | the hollow verb in bāb فَتَحَ is refused (`ajwaf-bab`): شَاءَ، خَالَ، كَادَ | the Lāmiyya reads these as فَعِلَ by the naql of the ʿayn's vowel (خِلْتُ، كِدْتُ، شِئْتُ), and the shelf files them under فَعَلَ (already in the v371-S hoca list) | Lāmiyya lam:L561–L574 |
| 6 | hamza seats: the engine writes the later convention (جَاؤُوا، بَدَؤُوا، أُوتِي، اِيتِ، يُؤَوِّبُ) | the stories' authored paradigms write جَاءُوا، بَدَأُوا، أُؤْتِي، اِئْتِ، يُأَوِّبُ — two spellings of one reading; the page's audit (`sjCellSame`) tolerates them by name | ʿIzzī L290–L291; Marāḥ L683 |

Measured with the Python twin against the shelf's stored paradigms (the books' forms as the packages hold them): 2,025 paradigms. 1,968 are
equal in every māḍī, muḍāriʿ and amr cell. 57 differ: 56 only by the spellings of row 6 or the final alif behind a yāʾ (يَحْيَى ↔ يَحْيَا, ʿIzzī
L268; both tolerated by the page's audit), and 1 by row 4 (ذ خ ر VIII). 4 more are refused (row 5).

## C · The lab's Form I passive goes by the root's base (v380, 2026-12-23; pending-scholarly-review)

The lab drew every hamzated root as a sound verb (أُتِيُوا، يُؤْتَيُ، جُيِئَ، أُمِمَ), seated a last hamza by its own vowel (يُقْرَؤُ) and wrote a sukūn on the
long wāw (يُوْعَدُ). Now `labFormI380` in the page and `LabFormI` in `tasrif/passive.py` build it by the base class and seat the hamza afterwards. The
expected cells were written from the books first: `qissa_core/tests/majhul380.json` (24 roots, both tenses, fourteen persons, book and line).
`MaqsudEngine.majhul` and `.seat` are unchanged.

For the hoca:

| # | question | what the lab does now |
|---|---|---|
| 7 | the passive of وَأَدَ، وَأَلَ، وَأَمَ، وَأَى، يَئِسَ (a weak fāʾ before a hamza): our books print none, but they give the pattern (ʿIzzī L308 «وَوَأَى يَئِي كَوَقَى يَقِي»; Marāḥ L677 counts وَأَدَ to the mithāl), so the past is وُئِدَ, وُئِيَ. Open is the seat in the present: يُوأَدُ (Marāḥ L683, by its own vowel) or يُوءَدُ (the later convention behind a long wāw, and what the lab's seat writes)? And the passive of أ ي ي and of ي م م: no book of ours has it | no table; before v380 the lab showed the right past وُئِدَ beside the wrong present يُوْأَدُ |
| 8 | the speaker's cell of أَمَّ and آلَ: أُؤَمُّ، أُؤَالُ, or the second hamza turned to a wāw (أُوَمُّ، أُوَالُ)? ʿIzzī L290 speaks only of a second hamza that is sākin | أُؤَمُّ، أُؤَالُ |
| 9 | the passive of a yāʾī mithāl in Form I: ʿIzzī L173 and Maqṣūd L601 give the rule on أَيْسَرَ (يُوسِرُ), none prints it for Form I | يُوسَرُ by the rule |
| 10 | يُحْيَى (as before): ʿIzzī L268 writes the active يَحْيَا | unchanged |
