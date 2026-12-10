# Design audit — 2026-12-10 (v371-D)

What I looked at: screenshots at a phone size (390×844, DPR 2) of the hosted copy (`tools/pubsplit.py` of `2fe7e63`), in Turkish (light,
«Cihaza uy») and in English (system dark): the door, a story (الأسد والفأر), the word sheet, the labs' home, the Alfiyya course page and unit
U10, the Iẓhār course and unit I-A01, the NEW Ḥurūf course page and two lessons (أل, في), Today's lesson, Settings. The images are kept in the
agent's scratch, not here. Measured on the same screens with the v351 rule (controls ≥ 44 px, nothing wider than the screen): **no
control under 44 px and no element wider than the screen on any of the ten screens** — the earlier passes hold. The weaknesses are
hierarchy, reading, and RTL/LTR mixing.

## Screen by screen

**The door (library).** Calm since v369-D: three compact cards and the edge of a fourth, one quiet line each. Weak: the student's level head
is cut at 390 px in Turkish («Seviye 2 Temel [Seviyen] 17 hikâye · 0…»); Today's lesson collapsed row cuts its own title in English
(«Today's less…», 103 of 122 px) and the goal line in both languages («Günlük hedef · %0 · …» — the day's XP never shows). Pictures:
الأسد والأرنب wears the well (the fable ends at the well — related, unlike the owner's lion / fountain example).

**A story open.** The Arabic is large and clear, the translation line calm. Weak: the header's one-line summary breaks with an orphan
(«… — a fable for Level / 1»; Turkish «… 1. seviye için / bir fabl») — one word alone on the second line, centred, under the title.

**The word sheet.** Good: the word, its gloss, «Dinle» and «Desteye ekle» in one hierarchy, the tabs 44 px. No change needed.

**The labs' home.** A clear grid by group, the search on top. Fine.

**Alfiyya course page.** The map, progress, the «Bu ders nasıl çalışılır» box: consistent. Fine.

**Alfiyya unit (the new explanation blocks, v371-X).** (1) The tag «açıklama bizimdir · hoca onayı bekliyor» trails the last word of the
summary as a dashed pill and BREAKS across two lines — half a pill at the line's end, the other half at the start of the next («açıklama
bizimdir ·» / «hoca onayı bekliyor»); the reader sees a torn frame inside the text. (2) Arabic quoted inside the Turkish / English text
(زَيْدٌ عَاذِرٌ, قَائِزٌ أُولُو الرَّشَدِ) is set at the Latin size in the Latin face's fallback and is not isolated: its punctuation and the Latin
around it can reorder. (3) The page captions under each verse («beyit 115 · s. 1/188») sit at the far LEFT edge while the verse ends at
the RIGHT — 300 px from the line they cite.

**Iẓhār course / unit.** The same three faults where the v371-X explanation stands in for a missing tercüme (25 units); otherwise fine.

**Ḥurūf course page (NEW, built by a content agent).** A seven-line paragraph before anything else; each of the 101 tiles carries a
four-line sentence of numbers in 11 px («rafta 16958 · motor 5 mânâdan 0 tanesini okuyor») — unreadable in a 104 px tile, and the one
thing a learner wants to see (which particles the engine can check) is buried in words. No sense of the three states (engine reads / only
the meaning decides / not told apart) at a glance. Numbers without thousands separators.

**Ḥurūf lesson (NEW).** (1) The head repeats the particle twice («أَلْ ال · Muğnî, s. 71–78»). (2) The explanation's tag breaks like the
Alfiyya's. (3) «Mânâlar» opens with one paragraph of five numbers («Rafta: 16958 kelime; motor 16876 tanesini okuyor; 0 …»). (4) Each sense's
head line wraps three ways — the name, a pill, «yazar 0 kez · motor 0 kez · ikisi birlikte 0 kez söylüyor» — the pill has the same grey for
all three states, so «motor ayırt ediyor» and «motor ayırt etmiyor» look alike. (5) Every sense shows all its Mughnī / Janā lines open:
في has 11 senses, the lesson is a 2,000–4,000 px wall of Arabic before the examples and the check. (6) The citation under each Arabic line
sits at the far left (as in the Alfiyya). (7) «Muğnî'nin … diğer notları (2)» is a section-sized heading with no disclosure mark.

**Today's lesson.** See the door: title and goal line cut on a phone.

**Every course (Iẓhār, Alfiyya, Ḥurūf).** The folding sections — the bābs, the Alfiyya's parts, «Bu ders nasıl çalışılır», the particles'
two groups — show no open / closed mark: their summaries are flex boxes and lose the browser's triangle, so a closed group («Diğerleri …
0 / 73») reads as a heading with nothing under it.

**Settings.** Clean groups, 44 px controls. Missing: any «About / Hakkında» — the owner wants the copyright notice in the app.

**Dark mode (system dark, English).** Contrast holds on every screen looked at; the Ḥurūf «reads» pill's green is the only colour
signal and reads as grey at 11 px. The covers keep their 20 % veil (v369-D).

## What is done about it (v371-D)

Fixed first — the Ḥurūf course page and lesson, redesigned to the Alfiyya course's pattern; then the in-app copyright («Hakkında» in
Settings); then the top five below, each the smallest change that fixes it:

1. The «our explanation · awaiting review» tag torn across lines → its own line under the text, never broken.
2. Citations under an Arabic line → under the line's own edge (the right), next to what they cite.
3. Arabic inside a Turkish / English explanation → isolated, in the Arabic face, a step larger (display only: the text is the same).
4. The story header's summary orphan → balanced lines.
5. The courses' folding sections (the bābs, the parts, «Bu ders nasıl çalışılır», the particles' groups) had no open / closed mark —
   their summaries are flex boxes, which drop the browser's triangle → a chevron that turns.

Not done (for later): Today's lesson collapsed row cuts its title in English and the goal line in both languages (tried: tighter button
padding gains 8 px of the 19–23 needed; the real fix is a layout choice — drop the goal line's «%0», which repeats the ring, or give the
head two lines — and the v340 pin on the first card's height must be re-measured, so it is the owner's call); the door's level head cut in
Turkish for the student's own level; the Iẓhār course's 100-square progress grid (a lot of ink for one number).
