# Development trace — January 2027

(Continues `dev-trace-2026-12.md`. Entries are never rewritten; a correction is a new entry.)

## 2027-01-01 00:22 UTC — v495 stamped, its third whole suite running; the games of v496 mended and merged; model and feeder started

- **v495 (`tmp/rel495`, d55dbaef the last mends, f058b7ab the stamp), scratch `rel495/close.out`, `suite3.out`.** The third whole suite started at 23:54, no result yet. Nothing pushed as code.
- **Correction to the entry of 22:22:** the one pixel was not a «half-pixel swing», as I wrote there. After that mend the check «v362» was red in three runs out of three, at the same place. Measured step by step: the sentence stands still on the screen; a chapter head drawn for the first time is a pixel taller, and the page's scroll number follows it. The check now asks for the sentence's place on the screen. Written that way it failed three more times on a sentence taller than the screen, where the page shows the asked word and not the middle; that case is now named. The whole-pixel threshold stays in the page.
- **v496, games: workflow ended (`tmp/oyn496`, b730c495), merged with v495 into `tmp/rel496` (15fac254; 4 files in conflict).** The two readers named 27 faults. The gravest stand in the LIVE app too: in the game of noun kinds 262 of the 325 questions whose answer is not «singular» had a false right answer (لِسَان a dual, مِسْكِين a sound plural); in Tasgîr about 145 diminutives and 124 nisbas were false. Now a word is asked only where the glossary or two readings of the measure agree: 15,135 → 2,646 and 9,950 → 5,889 questions. «Kur»: 2,044 sentences. Not done: the disagreement of two notes about «جلست قعودا» (held back), the games' opening still has tasks of 220 to 650 ms at 4x CPU, as on the base page.
- **v496, model (started 23:48, `tmp/bes496`, a4a781fb, scratch `bes496/`):** the labels the small model learns from were partly wrong (a verb labelled fāʿil). Own-clause labels right on 98.88 % of the nouns with one clear office (87.56 before); the model fitted anew 77.08 / 89.78 held out (66.82 / 81.61 on the old labels: the measure changed as well as the model). The second reader for typed sentences is being made; its largest planned list fell out because it is the Qur'ān itself.
- **v496, feeder (`tmp/mak496`, scratch `mak496/`):** al-Makūdī's iʿrāb beside the Alfiyya: 773 passages for 771 verses, 89 of 926 cuts dropped by hand, 50 drawn at random and read: 50 right. A second use was measured and left out: our engine names the office al-Makūdī names for only 226 of 753 nouns (30.0 %) of these verses.
- **v496, Atölye (`tmp/aty496`, 2849b623):** the one field is built; two readers have read it; a third engineer mends. Before the first card the hosted copy sends 400 KB again (416 on the joined v496 tree).
- The owner has said nothing new since 30 December. Reading page: 67 of 403. GitHub: no new run since 27 December.

## 2027-01-01 02:22 UTC — v495 pushed to the development branch (566fe529); GitHub is checking it

- **v495 pushed at 02:16 UTC as 566fe529** (ae564d43 and 40b9dcd4 on top of the stamp f058b7ab, this trace merged in). GitHub run 53074676306 is in progress. Not deployed: that is the owner's step, and he has not been told to take it yet.
- **Third whole suite (23:54 to 01:17): 1,011 of 1,014.** One of the three was a real fault: a visit to the game of the wujūh took its sixty questions from as few texts as would do, and in 4,000 simulated draws one visit in thirty had fewer than 12 kinds, the commonest kind up to 23 times. Now at most six of a kind while others are left: 14 to 24 kinds. The other two (search keystroke 21.4 ms of 15, a page that did not open in 30 s) failed again on a busy machine, then passed; side by side the live build's page gives the same keystroke times. The whole suite was NOT run again after these last changes; the named checks, 389 unit tests and the launch test were.
- **Found late, by the launch test of the hosted copy:** the code sent before the first card was 425 KB (limit 400), the core code 271 KB (limit 260). The suite does not measure it. Five names moved behind the first screen by hand: 397 and 244. `split_measure.js` ran over ten minutes without a word and was stopped.
- **Launch test of the whole, update from v494 included:** first run red on those sizes; the next run red twice (the waiting pill showed only «99»; one packed file was missing from the offline cache); then three partial runs and one whole run green, 72 of 72. The cause of those two was not found; the machine was loaded at the time.
- **v496, all four streams have committed, none is pushed:** `tmp/rel496` now holds the games and the pushed v495 (93883713).
  - Model (`tmp/bes496`, 55b3ceb7, scratch `bes496/`): the second reader for the sentence lab is fitted, but its cards are SWITCHED OFF: on vowelled lists it missed the bar set before the work. Second reader of the work to come.
  - al-Makūdī (`tmp/mak496`, 4df09cea, scratch `mak496/`): in the Alfiyya course, 773 passages; its two checks green. Second reader to come.
  - Atölye (`tmp/aty496`, head 2849b623, scratch `aty496/`): the third engineer writes that all 23 points of the two readers are gone through on the page; his last work is not committed yet. Left open by him: bare «والداي» not read, دَارِي first as a participle, the vowelling engine's own mistakes.
- The owner has said nothing new since 30 December. Reading page: 67 of 403.
## 2027-01-01 04:22 UTC — v495 is green on GitHub and the owner has the deploy steps; Atölye merged; model and feeder committed

- **v495 (566fe529) GREEN on GitHub:** run 53074676306, 02:16 to 02:47, every block and «every check, once» success. Told to the owner about 03:05 with the deploy steps, and with the two known faults (games of noun kinds and Tasgîr, mended in v496). Not deployed yet: last deploy run is still 27 December. He has not answered since.
- **Atölye: workflow ended (`tmp/aty496`, 026ef1c5), merged into `tmp/rel496` (e5de269a).** 21 of the 23 points of its readers are closed. NOT closed: the cold first answers are slower than before (root 4.3 → 5.8 s, sentence 8.0 → 8.9 s, Alâmet 8.2 → 8.7 s at 4x CPU); 19 of 3,617 vowelled nouns with a pronoun are still wrong in Alâmet. No fresh reader has seen its last tree.
- **The merge itself made two faults**, both found by the checks: the room Vecihler waited for ever (the queue dropped its keys as rooms that were left), and the lists of what Mîzân and Alâmet read were short for a typed line. Mended; the six named checks pass. Of the Atölye checks one is still red there: the ready table of «Sonunu sen harekele» is old, it is made anew when everything is in.
- **al-Makūdī (`tmp/mak496`, 9ce62e00, scratch `mak496/`): correction to the entry of 00:22.** I wrote «50 drawn, 50 right». That was the maker reading his own list. The second reader found eight faults, among them passages cut in the middle of a sentence and iʿrāb shown under another verse's number (601 held that of 599). 92 passages were cut, labelled or dropped anew: 760 passages on 770 verses (773 on 771 before). The changed rows have been read only by the one who changed them.
- **Model (`tmp/bes496`, 4770dc7f, scratch `bes496/`):** the second reader of the sentence lab gives +3.7 points on bare and +2.9 on vowelled nouns of held-out stories (79.5 → 83.2, 87.5 → 90.4), but on the lists of typed sentences we have seen it missed all of its targets (+2.0 to +3.6 points). Its cards ship switched OFF. A second reader is checking the stream since 03:59.
- **Over budget, before these streams too:** hosted core code 278 KB (limit 260), 434 KB before the first card (limit 400) on the joined v496 tree. To be split at the close of v496; no budget is loosened.
- The form on `main` for the deploy has no «stored_form» box; only the development branch's file has it. Asking the owner to tick it was not possible; nothing was changed.
- Reading page: 67 of 403, none new. Disk 4.4 GB free.
## 2027-01-01 06:22 UTC — a fresh reader found divine Names glossed as insults in the Atölye; v496 joined, refitted, and held back until that is mended

- **GRAVE, and my earlier word to the owner was too rosy.** About v495 I had told him that blessed names are no longer analysed as roots, verbs or diminutives. A fresh reader of the joined Atölye (scratch `read496/REPORT.md`, 03:50 to 05:40) typed «هو الله العزيز الجبار المتكبر» and was given الجبار «zorba» and المتكبر «kibirli»; diminutives were printed for al-Jabbār, al-ʿAzīz, al-Laṭīf and others. Allah, al-Raḥmān and the prophets' names were treated rightly. He read the v496 tree; v495 was not tried on the same sentences, but its table of names is the same. The owner was told at 05:45, and that waiting for v496 is a good reason not to deploy v495.
- **The same reader's other findings:** first reading right for ~187 of ~205 words and ~42 of ~50 bare sentences; Kavâid gives its green tick to «كَانَ أَخَاكَ مَرِيضًا»; wrong corrections are taught («رَأَيْتُ مَسَاجِدٍ» → مَسَاجِدًا); أَبُوكَ is glossed «Ebû Bekir»; the dark theme's legend cannot be read; a typed word is lost between rooms.
- **Running since 05:55:** workflow wf_bb01665d-db7, three engineers, each to be attacked by a new reader and then mended.
  - Names and words (`tmp/ade496` f710ef67, scratch `ade496/`): by its own sweep the bad answers about the Names fell from over 400 to 50 of 3,966; first readings done; not finished.
  - Judges of a sentence (`tmp/cum496` e0592ed9, scratch `cum496/`): 150 right, 150 wrong and 40 bare sentences frozen before the mending. Baseline: 2 of 150 right ones blamed; of the wrong ones the one field finds 98 (the right word in 91), Zabt finds 68 and calls 32 in agreement; 23 of 40 bare ones right.
  - Screens (`tmp/ekr496`, scratch `ekr496/`): edits made, nothing committed yet.
- **Model stream ended (c95bb130), merged.** Its second reader found that 325 nouns (321 in al-Kāfiya) had lost a right colour, that an 81 KB table went to every visitor while switched off, and that the claim «another office right 39 of 45» (not in this trace, but in the notes) was two wrong labels agreeing: with the lists mended 5 of 45 were right. All mended. Its cards stay OFF: the gain on bare text is now +10.5 %, 13 % was asked.
- **al-Makūdī mended after three more readers (06cc0745), merged:** 816 passages on 825 verses. The third reader had found 72 of 79 changed rows right and 33 verses empty whose iʿrāb is in the book; the next two named 17 faults in 150 rows, 16 mended; the last found 37 of 38 right. Read by agents only, by no scholar.
- **`tmp/rel496` = 51aabef5:** all streams joined, models, tables and records made anew (343 stories, 118,849 words). Hosted sizes 242 KB core and 398 KB before the first card (limits 260 and 400), measured before the last two merges. The whole suite has not run on this tree.
- **Faults of the joining, mended:** the side-by-side speed checks could not rebuild a v495 page (a source file was not carried along); the Python noun twin lacked the page's rule for «بجدي» (now 0 of 1,189,674 questions differ); a test of `tools/ml` read across a new block.
- **Older and live:** 42 stored iʿrāb lines in Qiṣaṣ al-Nabiyyīn 1, 2 and 4 contain the word «None», written by a generator. The generators are mended; the lines are not touched. The owner was asked whether the false words may be taken out.
- The owner has said nothing new since 30 December. Reading page: 67 of 403, none new. GitHub: no new run since v495's; no deploy since 27 December. Disk 4.9 GB free.
## 2027-01-01 08:22 UTC — the Atölye's three mends are committed; the first hostile reader shows that the mend of the divine Names brings in new grave faults; nothing merged or pushed

- **GRAVE, found before any release:** the mend of His Names (`tmp/ade496` 5b07bafb) reported «3,912 asked, 0 bad» by its own sweep. A new reader typed about 1,190 inputs of his own and found faults that the older page does NOT have. «والله الملك مات», «والله الملك ظالم»: in 17 of 17 bare oath lines the human subject is read as a Name of Allah, so that death, lying or theft is said of Him. «ضيفنا العزيز الكريم» and its like: about 15 of 18 human descriptions read as His Names. So the sweep measured what its maker had thought of and no more.
- **The same reader's other new faults in that branch:** the yā of nisba called a pronoun (عَرَبِيّ, 11–12 of 26 nouns); مُكْرَه cut to مُكْر; «أم المؤمنين» written الْمُؤْمِنِينِ (11 of 11); the bare word «undefined» on the English card of 5 of 71 Names; «سافر أبي أحمد» told as a kunya. All are in the mender's hands since 08:16 (scratch `ade496/`, its own PROGRESS.md); he has reproduced every line.
- **What did hold in that branch, by its maker's own checks:** first readings of everyday words 179 → 261 of 261; no impossible form among 150,284 printed strings; the core code file unchanged to the byte. Not proven: that a line typed a second time is not slower at 4x.
- **Judges of a sentence, `tmp/cum496` 42f2933c (scratch `cum496/`):** on its own frozen lists (150 right, 150 wrong, 40 bare; rules and lists from the same hand, so not the figure of an unseen list) right sentences blamed 2 → 0, wrong ones named 98 → 150, Zabt names 68 → 133 and falsely «agrees» 32 → 0, bare sentences whole 23 → 28 of 40. Price: Zabt's green on the shelf falls from 7,102 to 6,013 of 9,358 sentences, nearly all of them right ones now called «not judged». The speed check of the one field (200 ms at 4x) failed in 4 of 4 runs there and in 1 of 2 on the old page. A new reader is at it.
- **Screens, `tmp/ekr496` d9e1860c (scratch `ekr496/`):** the legend readable in the dark, the typed word travels between rooms, a reload stays in its room, addresses for all 43 rooms, the verdict beside the field; 9 new checks, red on the old page. A new reader is at it.
- **Older reds met again on single trees, not from this work:** «v342 — the stories' audit is triaged» (7 items) and «v368-ML» (عُوِّضَ). To be settled on the joined tree.
- Workflow wf_bb01665d-db7 goes on (names: last mend; the other two: reader, then last mend). `tmp/rel496` stands at 51aabef5; the whole suite has not run on it. v496 stays back.
- The owner has said nothing new since 30 December. Open with him: the word «None» in 42 stored iʿrāb lines; whether v495 is deployed now or v496 awaited. Reading page: 67 of 403, none new. GitHub: no new run, no deploy since 27 December. Disk 4.9 GB free.
## 2027-01-01 10:22 UTC — the judges of a sentence are mended a second time; the two other streams are on their last mend; nothing merged or pushed

- **All three hostile readers have now reported.** Each of the three streams had said its points were met, and each reader found new faults that the older page does not have. None of it has left the worktrees.
- **Judges of a sentence, closed: `tmp/cum496` 7c52577a (two commits since 42f2933c, scratch `cum496/`).** The reader put 751 sentences of his own to both pages. Of 272 right ones the one field blamed 32 (old page 23), Zabt 32 (old page 12); corrections were taught that no one writes (أَبْنَاءُكَ for أَبْنَاؤُكَ, جَرِيءًا for جَرِيئًا); «كَانَ نَبِيَّنَا دَائِمًا» was «corrected». Older faults, so in what is live as well: «أستغفر الله العظيم» read with the Name as the asker and glossed «kocaman», «هو المصور» read الْمُصَوَّر, «كلم الله موسى» read as «wound», «هو الجبار المتكبر» as «zorba, kibirli».
  - After the mend, on the reader's own sentences (now seen, so no measure of unseen ones): right 60, blamed 0; wrong 69, all named and rightly written; bare 50, wrong 0 (48 were wrong before).
  - **What stays:** a further list run before the last edits: of 240 wrong sentences 38 not fully handled, nearly all passed over in silence (رأيت قاضٍ, أُنزل القرآنَ); of 272 right ones 68 carried a mark, nearly all only «not judged». Those not handled were left out of the new check, and this is said here so that the check is not read as more than it is.
  - Shelf, 9,358 sentences: no right one newly blamed; Zabt's green 6,071 (7,102 before the whole stream). No Python twin for the `Cum496` rules. The paired speed check of the one field has not been run again.
- **Screens, `tmp/ekr496` 09cf0142 (scratch `ekr496/`), last mend under way:** its reader found «الجبار» and «المتكبر» typed alone on the front page still shown as «zorba», «kibirli» without a word that they are Names; bare «قل هو الله أحد» written قَلَّ in Zabt, Anla and the shop (both older); «ربنا» refused as muzâf; figures turned round in the game of numbers, and a carried verb put in İzâfet as a muzâf (both new).
- **Names of Allah and words, `tmp/ade496`, last mend under way since 08:16, uncommitted (scratch `ade496/`):** a new sweep of 99 Names in 32 frames, the human ones among them, stood at 86 wrong of 2,528 before the latest edits. The king who died and our guest are mended on the page by its own notes; not yet confirmed by anyone else. **Its second mend will need another new reader before v496 goes out**, since its first «0 bad» did not hold.
- Overlap to settle at the merge: cum496 and ade496 both now decide the gloss and ending of the Names in bare lines.
- `tmp/rel496` stands at 51aabef5; the whole suite has not run on it. Disk 4.6 GB free.
- The owner has said nothing new since 30 December. Open with him: the word «None» in 42 stored iʿrāb lines; v495 now or v496 awaited. Reading page: 67 of 403, none new. GitHub: no new run, no deploy since 27 December.
## 2027-01-01 12:22 UTC — the three Atölye streams are joined; two new readers are on the joined page; nothing pushed

- **The last mend of the Atölye ended at 11:50** (nine agents). Names and words `tmp/ade496` c8080444, screens `tmp/ekr496` 78c402f1, judges of a sentence `tmp/cum496` 7c52577a. All three are merged into `tmp/rel496` (6104bd2d), seven conflicts resolved by hand. Both streams had solved the Name that is also a common word: the calm card was kept; the looser gloss rule of ekr496 was dropped, as it would have brought «والله الملك مات» back as a Name.
- **Found at the joining, mended on `tmp/fix496` (e6cbdf98, not yet in `tmp/rel496`):**
  - The Zabt and Anla rooms took their vowels by another way than the Cümle room, so two rooms could write one sentence differently. There is one way now.
  - Older fault, so live as well: «نصر الله المؤمنين», «أحب الله المحسنين», «هدى الله الناس», «رزق الله العباد», «بعث الله النبي» were vowelled wrongly in every room, and «هزم الله الكفار», «أهلك الله الظالمين» still in Zabt and Anla. The makers' «0 of 6,186» had covered only their own verbs in one path. Mended; 42 probe sentences of our own, all read by us, so no measure of unseen ones.
  - «كلم الله موسى على الجبل» had come back as «wound» through the joining itself. Mended.
- **A false alarm of ours, corrected:** the 32 failing lines of the Tasgîr room (told to the owner as a fault of the joining) were the sweep reading the waiting sign «…» before the answer. The room is sound; the sweep and one check were mended, the check as strict as before.
- Seven places of the new tales where an engine speaks against the stored line were read one by one: the line is right in all seven, recorded in `story-audit-triage-delta-sahl496.json`.
- **Red now:** v355-N1 («مررت بزيدٍ الكريمُ», the cut naʿt told as a plain naʿt; in the mender's list), v368-ML (waits for the refit). v342 was red before its judgements were written and has not been run again.
- Hosted copy of the joined page: split, hub and worn with 0 failures, budgets held. Live sizes of v494 and v495 are untouched.
- **Running:** workflow wf_752dc513: two new readers (the Names and prophets; learner sentences against v495), then one mender, two other new readers, one closer. Scratch `rd496/`. The whole suite has not run on the joined tree. Disk 4.6 GB free.
- The owner has said nothing new since 30 December. Open with him: the word «None» in 42 stored iʿrāb lines; v495 now or v496 awaited. Reading page 67 of 403, none new. GitHub: last CI run is v495's, green; no deploy since 27 December.
## 2027-01-01 14:22 UTC — the joined Atölye page was not ready: two new readers found 117 fault entries; three menders at work by cause

**Running** (workflow wf_503375c7-7d7, started 12:51; plan, faults and notes in `scratchpad/rd496/`; nothing of it is committed yet):
- **V**, vowels and readings of a bare line (q-aty496, tmp/fix496 at 58913066, +341 lines uncommitted): a typed line that equals the middle of a shelf line no longer takes its first ending from there; duals and hundreds were being written at 13:58. At 14:13 it was measuring its speed.
- **J**, the judges of what a learner wrote (q-mak496): its own count, not yet checked by anyone else: right lines stripped to their endings, blamed by any judge 82 of 590 → 0; held-out 51 of 400 → 0. Of 374 planted wrong endings it names 186 → 323 and writes the right word 174 → 314, a wrong one 10 → 1. Writing its check and its notes.
- **N**, meaning and adab (q-bes496): a check of 506 bare lines with the Names, angels, prophets, Companions and men called after them (words of His deeds; «Hz.» and «ﷺ» only where the line shows who he is) is written; result not in yet.
Then follow: one joiner, two NEW readers, one closer.

**Found wrong since 12:22.** The two readers tried 875 + 590 inputs and wrote 117 fault entries. New in v496 and worst: «الله لا يظلم» got «اللهَ», «إن الله على كل شيء قدير» got «أنّ». Also in v495: right lines written with their endings only are called wrong; «Hz.» stands before ordinary men called Mûsâ or Yûsuf; «تاب الله عليهم» glossed «tövbe etmek». The makers' own «0 bad» sweeps had not shown these. The first workflow had one mender for all of it: stopped by me after the readers, before it changed anything, and built anew with three.

**Correction to the 12:22 entry.** It said the red check v368-ML «waits for the refit». That was wrong: the check held an old pin that wanted no passive of عوّض; the page now rightly writes عُوِّضَ, يُعَوَّضُ, and the pin was rewritten (58913066). v342 is green again. v355-N1 is still red («مررت بزيدٍ الكريمُ»), given to N.

**Landed on the server:** nothing but the trace. CI: newest run is still v495's (566fe529, green). No deploy run since 27 Dec.

**The owner:** no word since 30 Dec. Told at about 12:55 that the joined page is worse than reported and that v496 waits for these mends.

**Waiting on people:** the hoca's answers (67 of 403, none new); deploy v495 now or wait for v496; the word on the 42 stored lines with «None».
## 2027-01-01 16:22 UTC — one of the three menders has finished (61d3f34d, not merged); the other two are in their last checks

**Running** (workflow wf_503375c7-7d7, `scratchpad/rd496/`):
- **V**, vowels of a bare line (q-aty496, +404 lines, not committed): new late object `Satir496`, which asks which readings of the words make one sentence. A run of words out of the middle of a verse keeps its words from the shelf but not its endings. Its last smoke group stopped short of the end: 86 passed, 1 red (v355-N1, red before, N's task). The rest has to be run again. No final figures yet.
- **N**, meaning and adab (q-bes496, +372 lines, not committed): new late object `Meal496`; 593 lines read one by one, 98 more that must not move. Its fourth smoke run: 97 passed, 2 red (v374-QWD and «v495-AD the readers' lists»); mended since, fifth run going on. For its rule «a verb that takes an object and has none is the passive» it rewrote six lines of an older pin list (`tools/ad495_readers.json`): to be looked at by me at the merge.

**Finished: J**, the judges of what a learner wrote (61d3f34d on tmp/fix496-q-mak496; not merged, not pushed). Figures are J's own, on lists we have seen:
- right lines written with endings only, blamed by any judge: 82 of 590 → 0; on 400 kept back while mending 51 → 0;
- 374 planted wrong endings: named 186 → 324, right word written 174 → 315, wrong word 10 → 1.
- Not reached: Zabt still says «agrees» on 13 of the 374 wrong lines, mostly gender faults (75 before); about 4 % of the words in such lines get a far inner vowel, with no blame; «هذا قاضي عادلٌ» gets no answer.
- **Slower in one place:** the first endings-only line in Zabt after the page opens gets its verdict in 0.6–0.85 s (0.3–0.39 before), because it waits once for the word index.
- Bare-line figure of `cum496.js`: 114 words / 31 whole sentences, 116 / 33 in the older reference. The loss is older than J (same on 58913066).

**Landed on the server:** nothing but the trace. CI: newest run still v495's, green. No deploy run since 27 Dec.

**The owner:** no word since 30 Dec.

**Next:** V and N commit; joiner; two new readers; closer; then refit, whole suite, push.

**Waiting on people:** the hoca's answers (67 of 403, none new); deploy v495 now or wait for v496; the word on the 42 stored lines with «None».
## 2027-01-01 18:22 UTC — two of three menders finished, none of it merged; the container was restarted at 17:52

**Running** (workflow wf_503375c7-7d7, `scratchpad/rd496/`):
- **N**, meaning and adab (q-bes496): still not committed. It asked its fault list once more of its own page, found more to mend by cause, stopped its smoke run of 17:53 itself (21 passed, 0 red at that point) because the page was changing, and is writing its pins. The full closing run on its final page is still to come.

**Finished: V**, vowels of a bare line (69aee91d on tmp/fix496; not merged with J and N, not pushed). V's own figures:
- `cum496.js`: whole sentences 33 → 39, words 116 → 125; its own list 514 bare lines and 90 i'rab lines, 0 bad (278 bad with the new part switched off).
- On 2,000 shelf sentences 158 words better, **50 words worse** (wrong words 1672 → 1564); measured before its last small rules and not again after them.
- Still wrong: «جلست الأسرة حول المائدة» is read with «beds» for «family», «سكت المعلم وصمت الطلاب», «الولد مجتهد لكنه بطيء», «قتل ابن ملجم علي», «طه حسين», «اقرؤوا الكتب».
- **Slower in two places**, against the round's rule: the first answer on a freshly opened Cümle or Zabt page about 2.0 s (1.5–1.7 before), and in Zabt about 5 ms more for the first answer to each sentence. To be won back before v496 goes out.
- v355-N1 is green now but only by the order of the checks; its cause is not mended.

**Failed / lost:** the container was restarted at 17:52. N's smoke group of that moment was lost (59 passed, 0 red so far); no file was lost. The workflow went on by itself; N was started again in the same worktree and read its own notes.

**Landed on the server:** nothing but the trace. CI: newest run still v495's, green. No deploy run since 27 Dec.

**The owner:** no word since 30 Dec. Told at about 17:55 of the two finished menders, the wrong readings and the slower first answer.

**Next:** N commits; joiner; two new readers; closer; speed of the first answer; refit; whole suite; push.

**Waiting on people:** the hoca's answers (67 of 403, none new); deploy v495 now or wait for v496; the word on the 42 stored lines with «None».

## 2027-01-01 20:22 UTC — the third mender is done, the three are joined; the joiner is still checking; v496 not pushed

**State.** v495 is on the dev branch and green (run 53074676306), not deployed: no deploy run since 27 Dec. v494 is live. Nothing of v496 is pushed.

**Landed since 18:22 (local branches, not pushed).**
- Meaning and adab mender (`tmp/fix496-q-bes496`, f60a240d and 5131c10d; scratch `rd496/`, notes `NOTES-N.md`): one plan for a bare line (`Meal496`) asked by the field, Cümle, Anla and Zabt alike. 848 lines pinned, 147 that must not move. Its smoke groups: 150 PASS, 1 FAIL (the switch-off control of v373-INT); mended, and that check run again with two others: PASS. The full group was not repeated after this. Whole suite not run.
- Joiner (`tmp/fix496` in `/home/user/q-aty496`, scratch `rd496/join/`): e4892bc6 and 5db7c284 merge the two other menders; f0aeffaa, 499d1fb5, 240a836f join their rules where they spoke of the same line. It now runs the smoke groups and the 117 faults again on the joined page. No result of that yet.

**Found wrong or left.**
- On shelf sentences typed bare, the third mender's work brings 66 words nearer the book and 41 differ. Most of the 41 were wrong before, but some were right and are now wrong: يُكْتَمِ اللهُ → يَكْتُمُ, إِحْيَاءً → إِحْيَاءٍ, وأسلمُ → وأسلمَ, وأَخْذَهُ → وَأَخَذَهُ. To be measured again on the joined page.
- Speed: the very first answer of Zabt 843–861 → 918–976 ms, of the field 141–154 → 155–158 ms, measured while the smoke suite ran beside it. This comes on top of the two slowings already written down. To be won back before v496 goes out.
- cum496, bare part: 31 whole lines and 114 words right, against 33 and 116 in the older reference. The drop was there on 58913066, before these mends; cause not found.
- Not mended: «سأل محمد النبي», «حمده الله», «هدى القرآن», «قتل شهداء كثيرون», «صوت بلال حسن», lines lifted from a shelf passage that keep its jarr («سعيد بن جبير»).
- Six older pins were rewritten by the mender (passives such as «öldürüldü»). They have not been read by me yet.

**Next.** The joiner's result, then two new readers, then the closer; then the first-answer speed, the refit, the whole suite, and only then a push.

**Owner.** No message since 30 December. Reading page: 67 of 403, none new. Waiting on him: deploy v495 now or wait for v496; the «None» words in 42 stored lines.

## 2027-01-01 22:22 UTC — the joined page is read by two new readers: 134 faults, 18 of them adab and new in v496; the closer is at work; v496 not pushed

**State.** v495 on the dev branch, green (run 53074676306), not deployed; v494 live. Nothing of v496 pushed.

**Landed since 20:22 (local, `tmp/fix496` in `/home/user/q-aty496`).**
- Joiner finished at 21:14: 4e0bf16a, dd36a896 (scratch `rd496/join/`). Word-vowel layer and meaning layer now decide one line together. The 117 older faults were run again: none of the original firm false answers stands, by the joiner's reading; about twenty lines are still read wrongly and are listed in its report. Smoke groups it named: green after two mends of its own faults; the whole `^v496` group had one red, a control (see below). Whole suite not run.
- It changed three checks: the control of v496-R1V from 150 to 130 lines; two spellings of the Name count as one in v496-R1N and its control allows 4 green; a word left open is not «worse» in v496-ATY. Not yet looked at by me.
- Shelf sample of 1,476 bare sentences (11,055 words, a seen list): 1,303 words vowelled otherwise than the book, about 1,400 without the new layers.

**Found by the two new readers on the joined page** (scratch `rd496/faults3.json`).
- Names reader: 1,002 lines tried, 71 fault entries, 42 of them adab (14 new in v496, 28 also in v495).
- Learner reader: about 2,150 typed, 63 fault entries, 7 of them adab (4 new in v496, 3 also in v495).
- The worst, typed bare: «قتل في سبيل الله» is read with Allah as the doer of killing; «كفر الله سيئاتك» is glossed as declaring unbelief; «في كتاب الله» makes the Name mubtada; «تولاك الله» is glossed as turning away. So the mends of the day did not cover the speech about Allah; they covered the lines they were given. In the earlier report «none of 117 stands» this could not be seen.
- False blame on right sentences: رَبِّ before a command (also in v495), and an adjective after an article written with its fetha, اَلْوَلَدُ الصَّغِيرُ.
- Better than v495, same reader: right endings-only sentences blamed 3 of 423 (v495: 45); bare vowelling unlike the meant one in 108 sentences (v495: 197). The Sarf room was not tested by this reader.

**Running.** The closer (scratch `rd496/r2/`), since about 21:50 at the faults of both readers; its work is uncommitted in `q-aty496`. No result yet.

**Decided.** v496 does not go out while a bare line can show the Name with a wrong office or a disrespectful sense. If the closer mends only the lines named, the next step is a floor instead of more single rules: where the office of the Name is not sure, the page says nothing about it.

**Owner.** No message since 30 December; reading page 67 of 403, none new. Waiting on him: deploy v495 now or wait; the «None» words in 42 stored lines.

## 2027-01-02 00:22 UTC — the closer has built its mends and runs its last checks; nothing committed yet; v496 not pushed

**Correction.** The closer started at 21:34 UTC on 1 Jan, not «about 21:50» as the entry of 22:22 says.

**State.** v495 on the dev branch, green (run 53074676306), not deployed; v494 live. Nothing of v496 pushed.

**Running.** The closer, in `/home/user/q-aty496` (branch `tmp/fix496`, head still dd36a896; scratch `rd496/r2/`, `rd496/fin/`). Its work is uncommitted; a copy of the small files is in `rd496/safe/`. By its own note in CLAUDE.md «v496-R2» it has:
- a table of 337 whole moulds of a line (`Kalip496`: the sayings about Allah, prayers, hadith), which gives vowels, sense and office from one place;
- `Hakem496` round the three judges: «رَبِّ» before a command, the lām after «لَوْ» and others are no longer blamed;
- pins: 246 lines, 351 right neighbours typed bare, 403 right sentences for the judges, 55 judged ones; five older pins rewritten;
- its last long smoke run started 00:14 and is not finished. I have not checked any of these claims yet.

**What this does not prove.** The moulds are written by hand after the lines the readers named. Whether a line nobody named is safe is not shown by them. So, when the closer has committed, fresh lines with the Name will be taken from vowelled classical editions, typed bare and counted by machine: wrong vowel on the Name, wrong office beside it. If that count is not near nothing, the floor is built (silence where the office of the Name is not sure).

**Left by its own list.** «ولد الطفل», «وضعت الكتب», «من البيت إلى المدرسة», «كل عام وأنتم بخير», «لو كان هنا لساعدنا».

**Owner.** No message since 30 December; reading page 67 of 403, none new. Waiting on him: deploy v495 now or wait; the «None» words in 42 stored lines.
## 2027-01-02 02:22 UTC — the closer has committed; a small decider for the Name is ready beside the page

**Running.** Workflow wf_503375c7-7d7, last agent (the closer, /home/user/q-aty496, branch tmp/fix496, scratch rd496/r2 and rd496/fin). It has committed 2c731134 (01:37) and is repeating one unsteady check; it has not reported yet.

**Landed since the last entry (local branch, NOT merged, NOT pushed).**
- 2c731134 v496-R2: whole moulds for a bare line (Kalip496), prayers and deeds told as of Him, and three judges that spare right sentences. Its own pins: 246 lines, 351 that must not move, 403 right sentences.
- Its checks on the commit: the 514 lines and 90 iʿrāb lines «bad 0»; the field finds 150 of 150 wrong sentences and blames 0 of 150 right ones (Zabt finds 133 of 150); bare lines whole 39 of 40, words 125 of 127. These are lists the makers have seen.
- Its long smoke run: 150 PASS, 1 FAIL. The red one is v496-EKR, the Tab key at 390 px: the button «Sınıfa gönder» was reached out of sight. Run again alone: first FAIL with the same button, then PASS, a third run is going. So it is unsteady, and not yet explained.

**Measured by me on fresh text (scratch allah496/, nothing of it in the page).** Unseen lines with «الله» from vowelled classical editions, typed bare; the open half only, 1,026 places of the Name:
- closing vowel of the Name wrong: v495 118 (11.5 %), v496 before the commit 96 (9.4 %). The hand-written rules mended the lines they were shown and hardly moved unseen ones. This is the plain finding of this night.
- a small linear decider trained on 237,110 vowelled places: 98.3 % right on held-out books, 41 KB gz. On the 909 places it covers: the engine alone wrong 95, right 814; with the decider wrong 15, right 817, silent 77. About half of the 15 look like misprints of the editions; nobody but me has looked at them.
- the closed half (1,000 lines) has not been opened; it is for one last measure.

**The figure given to the owner** was these same ones, told as «bizim gördüğümüz cümlelerdeki sonuçlar».

**Next, by the plan already made.** Read the closer's report; put the decider into the page as Lafz496; the closed half once; then the slower first answers, merge, refit, the whole suite. v496 does not go out before that.

**Owner.** No new message since 30 December. Reading page: 67 answers of 403, none new. No Actions run since v495's green one (53074676306); no deploy since 27 December, so the live site is still v494.

**Waiting on people.** As in the last entry; first of all the «None» words in 42 stored iʿrāb lines, and whether v495 goes live or waits for v496.
## 2027-01-02 04:22 UTC — two checkers have reported; the learned decider stands in a working page

**Running.** Workflow wf_94fb2412-829, «the last round on the Atölye» (started 02:27, plan rd497/PLAN.md, 8 agents at most). Two of its first four parts are done, two go on; after them come a joiner, two new readers and a closer.
- Lafz496, the decider of the Name's closing vowel (/home/user/q-aty496, scratch rd497/lafz): in the page, not committed.
- Speed of the first answers, the keyboard check v496-EKR, the cause of v355-N1 (/home/user/q-mak496): edits not committed, a smoke run is going; no figure yet.

**Why the round was started: the closer's work did not reach unseen lines.** On 2c731134 the Name's closing vowel was wrong in 96 of 1,026 places (open half of my fresh lines), exactly as before its 246 new moulds. Whole words right on those lines: v495 4,341 of 5,751 (75.5 %), 2c731134 4,493 (78.1 %); 269 words better, 117 worse. No more single-line moulds are made.

**Lafz496, scored by me on its working page (same 1,026 places, by now seen lines):** wrong 96 → 19, right 930 → 945, silent 0 → 62. Not final: the pins, the sweeps and the cost in time are not reported yet, and the closed half is unopened.

**The old faults (read-only checker, 251 faults typed again as 516 lines):** mended 186, half mended 56, still wrong 9. So the earlier words «none of the firm ones stands» were too good. 15 of the 53 entries still standing touch adab, e.g. «ولي الله» is taken for a particle, «آمنتُ باللهُ» is not blamed, «الكافي» alone gets a visible damme. The largest cause, 23 of the 65 ids, is Anla choosing a meaning of its own instead of the reading the page shows.
- It also read the changed checks: 11 rewritten lines are good Arabic and as strict as before; **four controls or counts were LOOSENED by the joiner and the closer** (R1V control 150 → 130, the R1N and R2 control margins, v496-ATY's open word). They will be made strict again before v496 goes out.

**False blame, measured for the first time on 1,000 unseen right sentences from 234 classical books:** 2c731134 wrongly blames 40 (4.0 %; about 3.0 to 5.4), v495 164 (16.4 %, partly only skimmed). The whole gain is in lines typed with endings only; with all vowels typed v496 is no better than v495 (31 against 30). One reader's judgement. 500 more lines lie closed for the last measure.

**Owner.** No new message. Reading page 67 of 403, none new. No new Actions run; the live site is still v494.

**Waiting on people.** As in the entries before: the «None» words in 42 stored lines; v495 now or wait for v496.
## 2027-01-02 06:22 UTC — The decider for the Name and the speed part are committed; the joiner is putting them together

**Running.** Workflow wf_94fb2412-829. The joiner works in /home/user/q-aty496 since 05:27 (merge open, two files of it still in conflict state; not committed). After it: two hostile readers, then a closer. Nothing of v496 is pushed.

**Landed since 04:22 (local branches, not pushed).**
- `5d783e4c` (tmp/fix496) **v496-R3, Lafz496**: the last vowel of the Name in a bare line is decided by a small learned table. On our SEEN open lines, 1,026 places: 945 right, 62 silent, 19 wrong (before 930 right, 96 wrong). Agrees with the main conversation's own scoring at 04:22. Whole words right 1,871 of 2,333 and 2,640 of 3,418 (before 1,865 and 2,628). 26 neighbour words came out worse, 44 better. The two closed sets are unopened.
- `58feef5e` (tmp/fix496-q-mak496) **v497-HIZ, speed**: same answers on all lists compared. Typed 1.8 s after a room opens: Cümle 190 ms, Zabt 167–182, Anla 209 (v495: 188, 172–180, 232). The keyboard fault «button behind the tab bar» had its cause in the page and is mended (10 of 10 runs). A wrongly told naʿt is mended and v355-N1 made stricter.

**Failed, or not reached.**
- **Door budget red**: 400.44 KB of 400 KB before the first card. It was already over before the decider came (which adds 10 bytes). The budget is not touched; something must go out of the door.
- **Nine smoke checks are red on the branch** and were red before both parts: v495-NDW games, v491-UST talks, v495-YEN, v492-THL, v495-ILK, four of v495-MOT. The closer's 150 of 151 had not covered them. The speed part reports one of them (v495-ILK) as mended; the others are open.
- **v358 speed, the Alfiyya course** red: 237–249 ms against 216–241, equally red before this change; cause not looked for.
- **Speed aim not fully reached**: a bare or endings-only line typed at the very moment a room opens is still 113–238 ms slower than in v495. Engine time for a new line: endings-only 6.0 ms against 3.1, full vowelling 18.5 against 11.6.
- 19 places of the Name still wrong; the maker judges about 8 of them misprints of the editions (not checked by a second reader yet). «أكرم الولد الله» is still vowelled as an annexation: an adab fault, open.
- The whole suite has not been run on any of this.

**Owner.** No message since 30 Dec. Reading page: 67 answers, none new. No new Actions run; no deploy since 27 Dec.

**Waiting on people.** As in the 04:22 entry; new questions for the hoca: the sentence for an open Name («son harekesi açık bırakıldı: burada birden çok okunuş mümkün»), silence or nasb in «يسب الله», and whether «مررت بزيدٍ الكريمَ» should name the omitted verb. The maker's licence question about the weights is already answered by the owner's rulings on the classical editions of the dump.
## 2027-01-02 08:22 UTC — The joiner is still at work; its first long run shows 17 red checks

**Running.** Workflow wf_94fb2412-829, the joiner only, since 05:27, in /home/user/q-aty496 (scratch: rd497/join). Nothing committed since 06:22: the merge of `58feef5e` (speed) into `5d783e4c` (the decider) is open in the work tree, with a new part of its own on top (v497-SON: the old faults, the false blame and the adab list; new pins file `son497_pins.json`, 75 entries). After it come two hostile readers and a closer.

**Found wrong.** Its long smoke run so far: 92 green, 17 red. They stand in the older grammar groups, which earlier rounds had not run as a whole: v334, four of v342, v355-N1, v368-N, two of v368-Q, v332, v371-R, v374-QWD, v491-ENG, four of v495-AD. It is not yet settled which come from its own unfinished part and which were on the branch before; the joiner is now comparing the book examples with its part on and off. Seen in its output, not yet mended: a vowelled line read as «تَفَعَّلَُونَ» (two vowels on one letter) with every v496 part rested in turn.

**Failed or stopped.** No agent stopped. The red items of 06:22 (door 400.44 of 400 KB, v358 Alfiyya course speed, nine older checks) are not reported as settled.

**Owner.** No message since 30 Dec. Reading page: 67 answers, none new. No new Actions run, no deploy since 27 Dec. Disk 3.8 GB free.

**Waiting on people.** Unchanged from 06:22.
## 2027-01-02 10:22 UTC — The joiner: 17 red checks down to 4, false blame on the seen list to none; not committed yet

**Running.** Workflow wf_94fb2412-829, still the joiner alone (since 05:27, /home/user/q-aty496, scratch rd497/join). A third long smoke run began at 10:22. The two hostile readers and the closer have not begun.

**Progress, all uncommitted.**
- Long smoke run of 09:50: 186 green, 4 red (v368-Q class Qatr368, v371-R nine rules, v374-QWD, v495-AD the readers' lists). At 08:33 it was 172 green, 17 red. Whether these four are mended since, the third run will show.
- False blame on the 1,000 right sentences of the SEEN half: 7 lines blamed, none of them counted as false (4 misprints of the editions, 3 real faults in the line, by the earlier judging). It was 40. **This list was open to the maker while he worked, so the figure says little about new sentences**; the closed 500 will.
- The Name on our seen lines is unchanged by his work: 945 right, 62 silent, 19 wrong of 1,026.
- Speed of first answers on fresh pages: within about 5 % of the speed part's own page in five cases, the same work.

**To be checked by the main conversation after him.** He wrote the record `nahw374_page.json` again (3 lines), rests his new part Nazar497 while it is made, and widened one clause of `tools/ad495_sweep.js` so that two-letter names («الحق», «الحي») count as the shelf's own word. Each may be right; none is taken on trust.

**A near miss, handled.** His filter `v371-R` would also have matched the locked check «v371-R roles»; he saw it at 08:47 and stopped his own run before it was reached. No locked set was opened.

**Owner.** No message since 30 Dec. Reading page: 67 answers, none new. No new Actions run, no deploy since 27 Dec. Disk 4.0 GB free.

**Waiting on people.** Unchanged from 06:22.
## 2027-01-02 12:22 UTC — The joiner stands at 189 green and 1 red; the strict controls are back; still uncommitted

**Running.** Workflow wf_94fb2412-829, the joiner alone since 05:27 (seven hours, longer than planned), /home/user/q-aty496, scratch rd497/join. A fifth long smoke run began at about 12:18: 42 green, none red so far. After it: commit, two hostile readers, the closer.

**Progress, all uncommitted.**
- Long smoke runs (grammar and Atölye groups, not the whole suite): 10:22 run 189 green, 1 red (v496-R1N lines); 11:42 run 189 green, 1 red (v496-ATY: one task of 203 ms against 200). Of the 17 red of 08:33 none is red in the last finished run.
- The controls that the earlier joiner had loosened are strict again in his work tree, read in the diff by the main conversation: R1V asks 150 again (was lowered to 130), R1N and R2 have no margin any more: each line of the sample must turn red, and the exceptions stand by name. Two new checks v497-SON with their own controls.
- Two shelf lines no longer appear in the record `nahw374_page.json`, and one line of it was corrected («وفيه ضمير هو المفعول به» in place of «والضمير مضاف إليه» after a verb). Why the two lines fell out is still to be asked.

**Not reached yet.** Nothing of this is committed, no reader has seen it, the closed halves are unopened, the whole suite has not been run. The door budget (400.44 of 400 KB) and the Alfiyya course speed are not reported as settled.

**Owner.** No message since 30 Dec. Reading page: 67 answers, none new. No new Actions run, no deploy since 27 Dec. Disk 4.0 GB free.

**Waiting on people.** Unchanged from 06:22.
## 2027-01-02 14:22 UTC — the last round of the Atölye is joined; two hostile readers found a step back; the closer works

**Running.** Workflow `wf_94fb2412-829`, last of its eight agents: the closer `a2065aa663211b360`, since 13:52, in `/home/user/q-aty496` (scratch `cls497`). So far: it graded the page on the readers' lines and is fitting a small learned table for the inner form of a bare word (`cls497/v`). Nothing of his is committed; the tree is clean.

**Landed since 12:22 (local, NOT pushed).** `b7f58d83` on `tmp/fix496`: the speed branch `58feef5e` merged, and v497-SON (one judge for the field, Kavâid and Zabt; offices that follow the vowel shown; meanings of the reading shown).
- Last long run, all ordered checks: 189 green, 1 red. The whole suite has not been run.
- False blame on the 1,000 right lines we have seen: 0 counted false, 7 lines still blamed (before: 55 lines blamed by the joiner's count). On 300 lines unseen when drawn: 3 blamed at the first look (before 14).
- Planted faults in unseen lines: 173 of 178 found with all vowels (before 170).
- The Name on seen places: 945 right, 62 left open, 19 wrong, unchanged.
- Before the first card: 399 KB of 400 KB allowed (measured with `--only split`, before the last small edits). It was 400.44.

**Two readers on lines no maker had seen (13:21–13:52).**
- Adab reader: 560 lines (400 from books, 160 his own). 288 had some fault, 84 of them touch adab; most stand in v495 too, some are new. Examples: bare «هاجر رسول الله إلى المدينة» read with هَاجَرُ, «برأ الله عائشة» told as «created» (new), «لعلي» after قال read as لَعَلِّي, «يعرضون عليها» blamed in a verse. Last vowel of the Name against the books: 166 right, 3 different, 2 silent (v495: 163, 8, 0). Different vowel although shown «likely»: 147 words, v495 148: no gain there.
- Learner reader: right sentences blamed 0 of 240 (v495: 9 of 160 vowelled). Planted faults found 154 of 191 (v495 133). Bare simple sentences wholly right 77 of 80 (v495 58). Lines from books wholly right 38 of 100 (v495 36).

**Found wrong, plainly.**
- A STEP BACK against v495: as soon as the learner types one sign, for instance only a shadda («ذهب المعلّم إلى المدرسة»), the page says «Sonlarını siz yazdınız» and stops setting the endings: 28 of 28 such lines, 16 of 28 with a wrong office. v495 read these mostly rightly. v496 does not go out with this.
- Also new in v496: «شكرا جزيلا» read as a dual verb; «تاريخ ذلك» told as certain and wrong; «كتاباً» printed with two tenvins; «وعلي» after «ذهب عمر» read as «on me» in that line; the greeting missing at «Mûsâ» and «Îsâ» in some lines where v495 had it; three planted faults v495 found are passed in silence.
- «v496-ATY — the one field, its speed» is red: one task 269 ms at 4x against 200. It is unsteady: alone 176, 366, 180, 182. The pin stays.
- The joiner says an early run of his had `v371-R` in its filter, which also matches a locked check; he stopped it before that check was reached, and its log holds no result of it.

**Not measured yet.** The unopened halves (Name; 500 lines for false blame). The main conversation runs them once, after the closer.

**Waiting on people.** Reading page: 67 answers of 403, none new. Owner: no new message; v495 (566fe529) is green on GitHub and not deployed (no run since 27 Dec).
## 2027-01-02 16:22 UTC — the closer's mends are in and being tested; nine checks red in his long run so far

**Running.** Workflow `wf_94fb2412-829`, last agent: the closer `a2065aa663211b360`, in `/home/user/q-aty496` (scratch `cls497`). His code has been settled since 15:54; the long run of the checks (`cls497/smoke2.log`) stands at 136 green, 9 red, and goes on. NOTHING is committed yet: nine changed files and the new `content/models/vech497.json` lie in the worktree.

**What he made (v497-KAP, uncommitted; figures his, read by me in his logs).**
- A learned table for the reading of a bare word among its neighbours: 306 word shapes, 188 KB compressed, loaded late; it speaks only from .95. On 3,310 unseen lines (39,081 words) right words went 29,629 → 29,882; 240 mended, 8 made worse.
- Lines with one or two typed signs are read whole again when the reading bears every typed sign (the step back told at 14:22). «ملك» is left bare with its three meanings where the line does not decide.
- The readers' lines as a pin: 241 lines, 1,185 places; 95 places in 59 lines are still wrong and are named in the file.
- Unchanged: the Name on seen places 945 right / 62 open / 19 wrong; 7 of 1,000 seen right lines blamed, none counted false; planted faults 173 of 178 with all vowels (171 with endings only). Python: 391 tests green.

**Red in the long run so far, by name.**
1. «v358 speed: the Alfiyya course»: 282 ms against 254 (known since this morning).
2. «v495-NDW games»: three answers empty.
3–4. «v495-AD the readers' lists» (26 places, among them «سلیمان نبي» typed with Persian letters) and «v495-AD the default turned».
5–6. «v491-UST talks» (one line of a talk) and «v491-UST certainty» (the kept votes are not what the engine says now: a refit).
7. «v495-YEN»: «لا» answered «değil, -maz» where «değil» was asked (8 places).
8. «v492-THL» (the trap list). 9. «v495-ILK»: the first letter in Anla holds the page 851 ms at 4x against 700.
In his first, shorter run the model check «v368-ML» was red too. Most of 2–9 are older checks the joiner had named as not looked at. None is settled; no pin has been moved.

**Not run yet.** The unopened halves, the whole suite, the refit chain. v496 is not pushed.

**Waiting on people.** Reading page 67 of 403, none new. No new message from the owner. v495 (566fe529) is green and not deployed.
## 2027-01-02 18:22 UTC — the closer's second long run: 210 green, 11 red; ten of the eleven are older than his work

**Running.** Workflow `wf_94fb2412-829`, last agent: the closer `a2065aa663211b360`, in `/home/user/q-aty496` (branch `tmp/fix496`, head still b7f58d83; scratch `cls497`). He is looking for the cause of the one red check that may be his own. STILL NOTHING COMMITTED: ten changed files and `content/models/vech497.json`, `tools/kap497.js`, `tools/kap497_pins.json`, `tools/ml/vech497/` lie in the worktree.

**Since 16:22.**
- His first long run ended worse than the 16:22 entry showed: 199 green, 22 red. Several v496 checks (names, deeds, judges, cards) had fallen through his own new rules, e.g. «هاجر أم إسماعيل» read as «hicret etmek». Cause as he names it: his rules overruled older, surer ones, and two columns of a table were read one place off. He mended that.
- Second long run (`cls497/smoke4.log`, ended 18:15): 210 green, 11 red.
- He ran ten of the eleven again with his block switched off (`smoke_old.log`): red there too. So they came in with earlier joins of v496, not with him. Whether they are red on the pushed v495 was not looked at in this run.
- `ustad_votes.json` was written anew by its tool (26 places, none of them a «certain»): «v491-UST certainty» is no longer among the red. Both «v495-AD» checks are no longer among the red either.
- Python: 391 tests green.

**The eleven red.** v358 speed of the Alfiyya course (301 ms in this run; 282 in the run before, ceiling then 254); v495-NDW games; v491-UST talks; v495-YEN («لا»); v492-THL; v495-ILK (first letter); four of v495-MOT; and v496-R2 lines, which the joiner had green and which is now red because of an error thrown earlier in the run, place not found yet.

**Measured (his figures).** 3,310 unseen lines, 39,081 words: right 29,629 → 29,882; 240 mended, 8 made worse. The Name on seen places 945 right / 62 open / 19 wrong, unchanged. 7 of 1,000 seen right lines blamed, unchanged. Of the readers' places 94 are still named as wrong.

**Next.** If he leaves the ten, a short round for them alone, by cause and without moving a pin; then the unopened halves once, the refit chain and the whole suite. v496 is not pushed.

**Waiting on people.** Reading page 67 of 403, none new. No new message from the owner. No new Actions run; v495 (566fe529) is green and not deployed. Disk 3.6 GB free.
