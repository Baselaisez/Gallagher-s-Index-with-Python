# Vowelled Arabic and iʿrāb data: what a commercial, all-rights-reserved app may train on (v373-CORP, 2026-12-22)

**The owner ruled on 2026-12-23 that the Shamela dump's vowels may be trained on and shipped, every edition class: see the last section. What stands before it is the state before that ruling.**

The owner's question: vowelled training data as good as Tashkeela or better, that a commercial, all-rights-reserved app may be trained on.
Tashkeela (GPL-2.0) and the Quranic Arabic Corpus (GPL) are out. **A licence tag on the Hub is not the licence of the data**: each row
below was checked against the card, the paper or the data itself where this session could reach them. Share-alike (SA) and
non-commercial (NC) are «no» unless the owner says otherwise. «Ask» means the owner decides; it never means «use».

How it was read: the Hub search of 616 datasets and models (`…/scratchpad/lic/hf.txt`); the cards fetched one by one
(`…/scratchpad/corp373/cards/`); GitHub READMEs and LICENSE files over raw.githubusercontent.com; a web search where the host itself
is blocked here. **Blocked in this session, so NOT verified at the source:** arxiv.org, zenodo.org, data.mendeley.com, tanzil.net,
camel-lab.com, camel.abudhabi.nyu.edu. The GitHub API is not enabled for these repositories either. A row that rests on a search
snippet or on memory says so.

## The verdict in one paragraph

No clean vowelled corpus or diacritizer exists off the shelf. Every «MIT / Apache» diacritizer on the Hub was trained on Tashkeela
(its own card or paper says so). The MSA sets are machine-made and full of errors, and the large classical sets are Shamela again.
The one source that is as large as Tashkeela, classical and outside the GPL is **the Shamela dump itself, read book by book**. Its matn is
public domain; its vowelling is the editor's, and whether that vowelling carries a right is an **open legal question**. That is what
`tools/ml/shamela373.py` builds: **14.75 M words, 236 books, ship: false** until the owner rules. The books are split by the rights position
of their edition (class a / b / c / unknown, below) so the owner can rule class by class.

## Vowelled text: classical

| id | link | licence as written | what the data really is | size | vowels | register | hand-read quality | verdict |
|---|---|---|---|---|---|---|---|---|
| Tashkeela | huggingface.co/datasets/community-datasets/tashkeela | GPL-2.0 | 97 Shamela books (Zerrouki & Balla 2017) | ≈ 75 M words | full | classical | devside twin, 50 sentences read here: 8 with a wrong or missing mark (6 wrong) | **no** (GPL; the brief) |
| Abdou/arabic-tashkeel-dataset | hf | MIT (tag) | 45 % Tashkeela by its own card | — | full | classical | not read | **no** (GPL inside) |
| Misraj/Sadeed_Tashkeela | hf | CC BY-NC 4.0 | Tashkeela, cleaned | — | full | classical | not read | **no** (NC + GPL) |
| **AuthenticIlm/Shamela4_Full_DB** | huggingface.co/datasets/AuthenticIlm/Shamela4_Full_DB (rev 07554bee) | MIT (tag); the card: «The original texts are in the public domain … Research and personal use. Respect the intellectual property rights of muhaqqiqīn and publishers» | the whole Shamela 4: 8,589 books, one folder each (metadata with author, death date and edition card; pages with body and footnotes apart) | 19 GB | per book: 1,753 of 4,259 classical books < 5 % of letters marked; the mass > 85 % | all genres | **this round's corpus**: 100 sentences, 27 with a wrong or missing mark (9 wrong) | **ask the owner** (the editors' vowelling); built as `shamela373`, ship: false |
| MoMonir/shamela_books_text_full | hf | Apache-2.0 (tag) | the same library, parquet by category (15.7 GB) | — | as above | — | not read (a duplicate of the above) | **ask** (as above; not used) |
| Kandil7/Athar-Shamela4, salehabdurrahman12/…, rifky03/… | hf | MIT (tag) | mirrors of the same Shamela 4 dump | — | — | — | — | as Shamela4 (not used) |
| ReligiousLLMs/shamela_all_diacritized_fully | hf | none; empty card | 3.9 GB, «Shamela, fully diacritized», no provenance | — | — | — | not read | **no** (unknown origin; if it is Shamela, our extraction is the same thing with provenance) |
| ieasybooks-org/shamela-waqfeya-library | hf | MIT (tag) | OCR (Google Document AI) of 12,877 PDF scans of PRINTED editions | 5.1 M pages | OCR keeps few marks | all | not read | **no** (scans of modern prints; OCR drops the vowels) |
| OpenITI | github.com/OpenITI/RELEASE · zenodo 3082463 | CC BY-NC-SA 4.0 (from memory; zenodo blocked here — verify) | 11,195 texts, mostly from Shamela and other e-libraries | 2.25 bn words | mostly bare | classical | — | **no** (NC-SA; and bare) |
| Arabic Wikisource | ar.wikisource.org | CC BY-SA 4.0 (contributions) | transcriptions, some vowelled | small | mixed | mixed | — | **no** (SA) |
| Open-Hadith-Data | github.com/mhashim6/Open-Hadith-Data | ODbL / DbCL (its LICENSE) | 9 ḥadīth books with tashkīl, copied from `ceefour/hadith-islamware`, whose README says «Copyright (C) 2006-2014 Islam Ware» | 9 books | full | ḥadīth | not read | **no** (the uploader cannot license Islam Ware's database) |
| fawazahmed0/hadith-api | github | Unlicense | ḥadīth editions gathered from several sites | — | mostly bare | ḥadīth | — | **ask** (provenance per edition unknown) |
| LK-Hadith-Corpus | github.com/ShathaTm/LK-Hadith-Corpus | no licence file | the six books, Arabic-English, isnad/matn split | 39,038 ḥadīth | partly | ḥadīth | — | **no** (no licence) |
| Sanadset 650K | Mendeley Data | CC BY 4.0 (from memory; mendeley blocked) | narrator chains and matn from ≈ 926 books | 650 K ḥadīth | mostly bare | ḥadīth | — | **ask** (verify; few vowels) |
| Tanzil (Qurʾān text) | tanzil.net | CC BY 3.0, verbatim copies | the Qurʾān | 78 K words | full (Uthmani) / implicit (simple) | Qurʾān | — | **use** (already in use; the verse text only) |
| Quranic Arabic Corpus | corpus.quran.com | GPL | morphology and syntax of the Qurʾān | — | full | Qurʾān | — | **no** (GPL; the brief) |
| arbml/Ashaar_diacritized, fuaf24/… | hf | none | poetry scraped from web sites | — | partial | verse | — | **no** (no licence) |
| mysamai/ashaar-tashkeel | hf | Apache-2.0 (tag) | 6.9 M verses vowelled BY Fine-Tashkeel (trained on Tashkeela) | — | model output | verse | — | **no** (a Tashkeela model's output) |

## Vowelled text: MSA

| id | link | licence as written | what it really is | size | quality (hand-read here) | verdict |
|---|---|---|---|---|---|---|
| HeshamHaroon/arabic-msa-25k-saudi-male-tashkeel («the 25k MSA CC BY 4.0 set»; moesaif/… is a copy) | hf | CC BY 4.0 | text **written and vowelled by GPT-4o-mini** (its card), then read by Azure TTS | 25,000 sentences, 13–45 words | **20 random sentences: 12 carry a wrong mark or a misspelling** («الْمُحَتَرِفَةُ», «الطَّبَخِ», «لِلْتَّعَامُلِ», «مُناسَبَاتِهُمْ», «الْكُفَاءَاتِ», «تُعَقَدُ», «لِلزُّيَّارِ» …); the card's own example lacks a shadda («الطَاقَةُ») | **no** (quality; also the generator's terms) |
| Misraj/SadeedDiac-25 | hf | CC BY-NC-SA 4.0 | 1,200 paragraphs; WikiNews + written MSA | small | — | **no** (NC-SA; already used for evaluation only) |
| WikiNews diacritized test set (Darwish et al.) | — | Wikinews text CC BY 2.5; the annotation's terms not stated | ≈ 18 K words | small | — | **ask** (evaluation only at most) |
| NahwAI/arabic-tashkeel-speech | hf | CC BY 4.0 | 1,093 short sentences read aloud on Nahw.ai, each recording human-approved; the TEXT's source is not stated | 1,093 lines | 12 read: partly vowelled (long-vowel letters bare, pausal endings), children's-story register; no wrong mark seen | **ask** (tiny; the text's source unknown) |
| riotu-lab/tashkeel-arabic-sentences | hf | «cc» | sentences of ImruQays/Alukah-Arabic (alukah.net articles) with ≥ 30 % marks | 132 MB | — | **no** (a copyrighted web site's articles) |
| 0xAgamy/arabic-sentences-diacritics | hf | MIT (tag) | 70 ePub books from a Telegram channel | 108,778 pairs | — | **no** (copyrighted books) |
| freococo/arabic_tashkil_dataset | hf | CC BY-NC-ND 4.0 | — | — | — | **no** (NC-ND) |
| DIA2-Arabic/* | hf (gated) | Apache-2.0 (tag) | «DIA2-Tashkeela-Gold» is Tashkeela; the others are not described | — | — | **no** for the Tashkeela part; the rest **ask** (gated, undescribed) |
| Arabic Treebank (PATB) | catalog.ldc.upenn.edu | LDC licence (fee; commercial terms on request) | newswire, fully vowelled by annotators | ≈ 700 K words | — | **ask** (cost; the cleanest MSA gold that exists) |

## iʿrāb / syntax labels

| id | link | licence as written | what it is | verdict |
|---|---|---|---|---|
| **MASAQ** | data.mendeley.com/datasets/9yvrzxktmr | CC BY 3.0 (the Mendeley page, from a search; the host is blocked here) | the whole Qurʾān on Tanzil's text, 131 K morphological and 123 K syntactic entries, 72 roles, by linguists «using traditional iʿrāb methodologies» (Sawalha et al.; MASAQ Parser, CLRel 2025) | **ask the owner, first among these**: it could replace the role labels of `quran-roles` (Dār al-Ṣaḥāba 2006, in copyright). Check first that it is not built on the Quranic Arabic Corpus (GPL). |
| UD Arabic-PADT | github.com/UniversalDependencies/UD_Arabic-PADT | CC BY-NC-SA 3.0 (README) | newswire dependencies | **no** |
| UD Arabic-PUD | github …/UD_Arabic-PUD | CC BY-SA 3.0 (README) | 1,000 Wikipedia sentences | **no** (SA) |
| UD Arabic-NYUAD | github …/UD_Arabic-NYUAD | CC BY-SA 4.0 annotation, released without the text (PATB, LDC) | — | **no** |
| Camel Treebank (CamelTB) | treebank.camel-lab.com | not verified (host blocked); CAMeL Lab's parser page is research-only | 188 K words, MSA + classical, CATiB style | **ask** (verify the terms) |
| I3rab treebank | arXiv 2007.05772 | not found | a dependency treebank on traditional grammar | **ask** (verify) |
| Quranic Arabic Corpus treebank | corpus.quran.com | GPL | — | **no** |
| ihessahAlharbi/irab_scraping_dataset | hf | none; empty card | 313 KB, scraped | **no** |
| The v372 classical iʿrāb corpora (this repository) | `content/eval/iarab372_*` | public domain (authors d. 338–911 H) | role labels the classical books state | **use** (in use) |
| Nahw.ai | nahw.ai | the one dataset it published is the speech set above | no iʿrāb data published that was found | — |

## Models

| model | licence | trained on (its card or paper) | verdict |
|---|---|---|---|
| CATT (abjadai/catt; `catt-tashkeel`) | Apache-2.0 (code and weights) | **the whole Tashkeela** (1,658,325 samples; the paper, via a search snippet — arxiv blocked); its `dataset.zip` is that training set | **no** (GPL data) |
| basharalrfooh/Fine-Tashkeel (+ ONNX) | MIT | ByT5 fine-tuned «on a Tashkeela data set» | **no** |
| Etherll/Tashkeel-700M, -350M (+ GGUF) | Apache-2.0 | `arbml/tashkeela` | **no** |
| ahmadsy/tashkeel-nano-1p1m-commercial | Apache-2.0 | Tashkeela (GPL-2.0, via CATT's release) + Wikipedia (CC BY-SA) labelled by CATT — its own table | **no** (GPL + SA, despite the name) |
| ahmedsamirtarjama/Tashkeel-v2, -50M, -v3 · gyoom-sa/Tashkeel-v3 | Apache-2.0 | Sadeed_Tashkeela (CC BY-NC) / not stated | **no** |
| ahmedsamirtarjama/Tashkeel-v4, Rabe3/Tashkeel-v4-Saudi | «Tashkeel Research-Only License» | — | **no** |
| nizarun/HAT-Tashkeel-803M · oddadmix/Emhotob-50M-Tashkil-v2 | CC BY-NC-SA · CC BY-NC-ND | — | **no** |
| Abdou/arabic-tashkeel-flan-t5-small | none | Abdou's dataset (45 % Tashkeela) | **no** |
| glonor/byt5-arabic-diacritization, JadwalAlmaa/qwen3-0.6b-tashkeel, Bisher/* | none / Apache | not stated / Fadel (Tashkeela) | **no** (unknown or Tashkeela) |
| Shakkala (Barqawiz) · Shakkelha (AliOsm) | MIT | Tashkeela | **no** |
| Mishkal (linuxscout) | GPL | rules + lexicon | **no** |
| NAMAA-Space/Cohere-Speech-Tashkeel-* | Apache-2.0 | speech → vowelled text (ASR) | **no** (not a text diacritizer) |
| camel_tools | MIT (code) | its data packages each carry their own terms (some from LDC data) | **support only**, as today |
| CAMeL-Lab/bert-base-arabic-camelbert-ca | Apache-2.0 | pre-trained on OpenITI (whose release is NC-SA, see above); learns no marks | **use** (the owner's base today); flag for the owner: an NC-SA pre-training corpus under Apache weights |
| The owner's own fine-tuned model (v372, `sources ship`) | own | the shelf, quran-roles, the owner's records, the v372 iʿrāb corpora: no Tashkeela | **use**; this round's machine check runs it |

## What this means

1. **Round 3 of the owner's model on Colab** can take `shamela373` as a plug source (`ft_data.py build --plug …/shamela373_plug.jsonl`).
   Because the source is non-shippable, the main bundle already leaves it out. An experiment bundle (`--experiment`) can carry it, so the
   gain can be measured before the owner rules on the editors' rights. Class (a) alone is 0.55 M words; everything is 14.75 M.
2. **The app's vowelling prior (Tashkil369)** can be fitted on the same corpus once the owner rules. Today it has 94,334 clean words; with
   this corpus it would have 14.7 M, against 9 M of Tashkeela before.
3. **For the owner to decide:** (a) the editors' vowelling, class by class (`tools/ml/shamela373_books.json`: a = printed ≤ 1955 or every
   named editor dead by 1955; b = no editor named / Shamela's or Jawāmiʿ al-Kalim's own typing; c = a named editor or a publisher of a print
   after 1955; unknown = the card does not say); (b) MASAQ for the Qurʾān's roles; (c) the LDC treebank for MSA gold (a fee).

## The corpus built this round: `shamela373` (tools/ml/shamela373.py)

| | |
|---|---|
| source | the Shamela 4 dump above, pinned at revision 07554bee |
| books | 236 (of 4,259 classical candidates; 1,062 passed the vowel bar; genre and per-book caps decided the rest) |
| words · pieces | 14,745,455 · 1,126,382 pieces of 4–25 words |
| by genre | ḥadīth 2.50 M · fiqh 2.50 M · tārīkh 2.00 M · adab 1.99 M · tafsīr 1.88 M · ʿaqīda 1.50 M · sīra 1.46 M · naḥw 0.96 M · other 0.06 M · shiʿr 0.02 M |
| by edition class | a 0.55 M (5 books) · b 0.06 M (19) · c 12.13 M (174) · unknown 2.01 M (38) |
| licence tag of the plug | ship: false · teach end + diac |

**Quality, by hand** (100 random pieces, spread over the genres, read by the agent; the first 50 drawn before the final tidy, the second 50
after it): **27 carry a wrong or a missing mark; 9 carry a wrong mark** (an ending against the syntax, e.g. «عَبْدُ اللَّهِ بْنِ عِمْرَانَ»,
«لِحَنْظَلَةُ», «يَحْيَى بْنُ إِسْحَاقِ»; a wrong stem vowel, e.g. «يُوشَكُ»; a misprint, e.g. «الُمُسْلِمِينَ»). 18 only lack a mark, mostly on the
lightly vowelled verse and lexicon books (masked in training: an unwritten mark is no label). **Tashkeela, read the same way** (100 pieces
of its six dev-side books in `devside_vowel.jsonl`, filtered by v369 with the same 80 % rule): **15 with a wrong or missing mark, 10 with a
wrong mark** (a closing sukūn before the waṣl ×4, «وَاَلَّذِي», «الأُُمَرَاءُ», «وَمِنْ يَفْعَلْ» …). So the wrong marks are about the same (9 vs 10
in 100; the samples are too small to tell them apart), and our corpus misses more marks (18 vs 5). Per word, on 2,000-word samples of each,
the share of words with every letter labelled is the same (97.2 % against 96.7 %).

**Quality, by machine** (agreement with the owner's v372 model, which learned from no Tashkeela; about 2,000 words each):

| | whole word | letters | ending |
|---|---|---|---|
| shamela373, even over its ten genres | 84.49 % (1,645 / 1,947) | 95.20 % | 94.59 % |
| Tashkeela's dev side, four genres | 86.70 % (1,688 / 1,947) | 95.87 % | 96.15 % |
| adab + fiqh + ḥadīth only: shamela373 · Tashkeela | 87.0 % (508 / 584) · 86.6 % (1,275 / 1,472) | | |

Overall ours agrees a little less; on the genres both hold it is equal. Verse is the weakest (68.1 % of 69 words). Dev-side was part of the
model's DEV set and is not tidied, so this is a rough comparison. A disagreement may also be the model's own fault.

## A fault in this corpus's Tashkeela wall, found on 2026-12-23 (v377-ML)

**What.** The wall compared titles as strings. Three of the 236 books are Tashkeela books under another wording, all on Tashkeela's training side:

| Shamela book | as its card says | Tashkeela title | class before | words | pieces |
|---|---|---|---|---|---|
| 86 | شرح الخرشي على مختصر خليل - ومعه حاشية العدوي (d. 1101) | شرح مختصر خليل للخرشي | a | 250,022 | 20,657 |
| 1446 | الأم للشافعي - ط الفكر (d. 204) | كتاب الأم للشافعي | c | 250,015 | 15,553 |
| 5783 | الفتاوى الكبرى الفقهية، ابن حجر الهيتمي (d. 974) | الفتاوى الفقهية الكبرى | unknown | 32,907 | 1,978 |

**How it was found.** Before a trial with the vowels of classes a and b, the class-a list was read: al-Kharshī, whose name is in Tashkeela's list. Then
every book was matched by work: the author's year of death or name, and the words that name the work (`tools/ml/tk_works.py`, all 97 titles). The other 68
books by authors of that list were read by title: they are other works. Over the 4,259 candidates the same match finds 37 titles; a few are
other works by the same author (e.g. 1539, 3253, 4905), which only errs on the safe side; none of the 34 besides these three is in the corpus.

**The classes now.** These three have no class: they are walled. Class a is 4 books, about 0.31 M words (was 5 and 0.56 M); `shamela373.tk_wall` asks
`tk_works.py` too, so a new build leaves them out.

**What of them was used, checked in the files.**
- The letters-only set `bare_v373.jsonl.gz` (1,126,378 rows): 38,188 rows, 526,000 words are theirs. No row of the set carries any vowel mark.
- From it: the silver of table L (the second table) read those letters and put our own teacher's vowels on them; round 3's transfer set holds
  15,123 of its 450,000 rows (letters only). Round 2's student s6 took the first 150,000 rows: none is theirs. The first silver (24,000 runs) comes
  from three other books.
- No vowel of this corpus, of any class, was ever a label: the plug has been `ship: false` from its first day and is in no bundle.
- The letters came from the Shamela dump, not from Tashkeela's files.
- **Ruled by the coordinator (2026-12-23): table L stays.** The wall keeps out Tashkeela's files and its vowels; the letters of a classical text from the Shamela
  dump, vowelled by our own teacher, do not come from it. **The teacher saw no walled vowel in its training.** It is round 2's seed 372, taught on
  7,960 rows of the shelf, 3,497 of the Qurʾān roles (TRAIN sūras), 289 of the owner's TRAIN records, and 515 + 454 rows of the classical iʿrāb books
  (Qurʾān, ḥadīth), from the base CAMeLBERT-CA (Apache-2.0); so its own log says (`args.json`, sources «ship»).
  Its choice file (step, seed) did hold 2,750 rows of `devside_vowel.jsonl`, part of them Tashkeela's; the choice is the same without them.
- **When L is built again for another cause, these three books are left out.**

## THE OWNER'S TWO RULINGS OF 2026-12-23 (they stand above everything this file says before)

His words, as the coordinator passed them on:
1. 16:35 UTC: «We can use yhe same books with Tashkeela. Arabic lexicon-corpus does not belong to them. We can use however we want.»
2. 16:48 UTC, asked in writing whether the vowels of new editions may go into the model that ships: «Yes, use the new editions' harakat too, keep developing engines oops better for model».

**Open now, for training and for shipping:** the text of classical works read by us from the Shamela dump, letters and vowels, of every edition class (a, b, c, unknown); the 97 works that Tashkeela also holds
among them, with 86, 1446 and 5783 back in; al-Tibyān of al-ʿUkbarī too.

**Still out:** Tashkeela's own files and everything made from them (rows, tables, models, our old parts trained on them), not even to mend a line; every other GPL source; the locked sets, the exam, the owner's
TEST records; every evaluation row, by its six-word runs; «صور من حياة الصحابة» (a modern author's own work, not an edition of a classical text). The tables above are unchanged for all other sources.

**How it is kept.**
- Each row carries its proof of source: the Shamela book id and the page (`id` = book:page.piece), its edition class, and the pinned revision of the dump. If a ruling is ever taken back, class by class or book by
  book, the rows can be found and left out.
- `tools/ml/tk_works.py` is a report now, no longer a wall. `shamela373.py index --works` reads those works from the dump.
- **The 12 works that supply our measuring sets stay out of training whole** (6 of the dev side, 6 of the locked side; corpus_split.json), not only their matching sentences: a model taught on the rest of a book is
  flattered by a test from that book. This is a rule of measurement, not of licence.
- The madrasa books and the owner's gold stay the main source and win every conflict; the dump gives breadth. A mark that is not printed is no label.

**What the rulings do not settle, for the record.** Whether an editor's vowelling carries a right of its own is a question of law that nobody has answered here; the dump's card asks to respect the editors' and
publishers' rights. The owner has decided to use them. The vowels in the dump and those in Tashkeela may go back to the same typed copies; that was not examined, and Tashkeela's files were not opened for it.
