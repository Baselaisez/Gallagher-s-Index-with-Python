# Madrasah source extracts

Text extracted from study materials supplied by the project owner (Turkish
madrasah curriculum, Ottoman-Turkish medium). These are **reference material for
authoring**, not app content: nothing here is shipped to the reader. The grammar
registry cites these works in each note's `classicalSources`.

| File | Source | Extracted from |
|---|---|---|
| `awamil-birgivi-ottoman.txt` | العوامل — Birgivi's *Awamil*, Ottoman-Turkish commentary | `AVAMİL (ni SON HALİ).docx` |
| `awamil-birgivi-tables.txt` | The same work's classification tables (the sixty governors and their governed forms) | tables of the above |
| `izhar-amil-mamul-irab.txt` | إظهار الأسرار — Birgivi's *Izhar*, âmil / ma'mûl / i'râb intensive | `izhar_amil_mamul_i_rab_kamp.doc` |
| `izhar-sual-cevap.txt` | *Izhar* question-and-answer study text | `izhar_sual_ve_cevaplar_tam.doc` |

A fifth upload (`2SARF.rar`, a sarf curriculum: Emsile, Bina, Maksud, and
weak-verb conjugation templates) could not be opened — the archive uses a
compression method the available extractors do not support, and every member
unpacked to zero bytes. Its file listing is preserved below in case the material
is re-supplied in another format.

<details><summary>2SARF.rar listing</summary>

```
1-EMSİLE/EMSİLE TAKSİMAT.jpg
1-EMSİLE/SÜLASİ MUHTELİFE ÇEKİMİ.xls
1-EMSİLE/ZİYADE BABLARDAN MUHTELİFE ÇEKİMİ.xls
1-EMSİLE/ziyade babların muhtelife çekimi harekeli.doc
1-EMSİLE/kelimeler 1.xls
2-BİNA/SUALLER.docx
2-BİNA/İLMİ SARFIN BABLARI arap.doc
3-MAKSUT/MAKSUT ÇALIŞMA KAĞIDI ÜNİ/...
4-KELİME ÇEKİM ŞABLONU/misal-i vavi.xls, misal-i yayi.xls,
    ecvef-i vavi.xls, ecvef-i yayi.xls, nakıs-ı vavi.xls, nakıs-ı yayi.xls,
    Z-DÜRER KELİMELERİ.xls
```
</details>

## What these sources changed in the app

**The Emsile-i Muhtelife** (`ZİYADE BABLARDAN MUHTELİFE ÇEKİMİ.xls`, which did
open). The app already had the *muttarida* — the fourteen-person conjugation
table. It did not have the muhtelife: the fourteen **forms** built from a single
verb, which is the first table of the madrasah curriculum. That table, with the
Turkish form names taken from this source, is now the fourth tab of the
Conjugation panel.

**The Awamil taxonomy.** `awamil-birgivi-tables.txt` is a complete map of the
domain — the governors (20 prepositions, the 8 sisters of inna, the 4 nawasib,
the 15 jawazim, the 9 analogical and 2 abstract governors) and, more usefully,
the governed forms: 9 marfu', 13 mansub, 2 majrur, 1 majzum, 5 by
apposition. Grammar notes carry an `awamil` field placing each in this scheme,
so the registry is organized by the tradition's own categories rather than
ad-hoc ones, and gaps in coverage are visible.

## A note on method

These are teaching texts with their own emphases; the aim is to follow the
classical framework, not to reproduce any single book. A rule enters the
registry when it is attested across the tradition (Emsile/Bina for sarf, Awamil,
Izhar, al-Kafiya and Qatr al-Nada for nahw), with story examples hanging off the
rule rather than defining it.

## Second batch

| File | Source | Status |
|---|---|---|
| `mensubat.txt` | المنصوبات — the thirteen governed-in-nasb categories, 237 questions in Ottoman Turkish | extracted |
| `ZİYADE BABLARDAN MUHTELİFE ÇEKİMİ.xls` | Emsile-i Muhtelife for the augmented babs | extracted (see above) |
| `SARF ... Kopya (7).xls` | blank conjugation worksheet: muttarida x (ma'lum / majhul), nun al-tawkid, muhtelife | extracted |
| `ZDÜRER KELİMELERİ.xls` | vocabulary from al-Durar | extracted |
| `SULH.doc`, `VAKIF_MALI.doc` | fiqh passages (sulh, waqf property) | **no recoverable text** |

The two fiqh documents could not be read: their WordDocument streams are
essentially empty — no text runs under any of the plausible encodings, and no
embedded images either. Re-supplying them as `.docx`, `.txt` or PDF would let
them become Level 5-6 stories, which is what they are suited to.

The Mensûbât file filled the gap the Awamil taxonomy had exposed: six of the
thirteen mansubat had no note. Each new note now quotes that source's
definition, and chapter 2 of the Abu Yusuf wasiyya was authored to give three
of them real examples rather than invented ones.

The SARF worksheet also shows two dimensions the app does not yet model:
**ma'lum / majhul** (active and passive) and the **nun al-tawkid** forms. The
passive already occurs in the corpus — تُسْأَلُ in Abu Yusuf 2:s8 is analyzed
as mabni li'l-majhul — so the data supports it before the tables do.

## Fourth batch — sarf rules and balagha

| File | Source | What it gave the app |
|---|---|---|
| `ilal-misal-ecvef-naqis.txt` | كواعد الإعلال — the i'lal rules for the three weak classes, Ottoman Turkish | the `mithal-verbs` and `naqis-verbs` notes, and a rewritten `hollow-verbs` |
| `bablara-nakil-tablosu.txt` | «bablara nakil» — 11 roots × 12 augmented babs | the `augmented-babs` note |
| `masdar-sifa-mubalagha-vezinleri.txt` | 32 masdar patterns, 17 sifa mushabbaha patterns, 8+1 mubalagha patterns | the `sighat-mubalagha` note |
| `alaqat-al-majaz-balagha.txt` | علاقات المجاز — the relations licensing figurative usage | not yet used — see below |
| `talkhis-al-miftah-balagha.txt` | تلخيص المفتاح (al-Qazwini), Ottoman-Turkish commentary, 247k Arabic letters | not yet used — see below |

### The i'lal document is a verification, not just a source

Every weak-verb paradigm in the corpus was hand-written before this document
arrived, on the principle that a derived form is a guessed form. The rules it
states confirm each of them independently:

| Rule in the source | Form already in the corpus |
|---|---|
| after dropping the alif, the preceding fatha becomes damma for a lost و, kasra for a lost ي | قُلْنَ, قُمْنَ, كُنَّ — and بِعْنَ, كِلْنَ |
| moving the vowel back, then dropping the weak letter when two sukuns meet | لَمْ يَقُلْ, لَمْ يَبِعْ |
| in the passive madi the damma goes and the kasra moves back | قِيلَ, بِيعَ, خِيفَ |
| the و/ي after the alif of the ism fa'il becomes hamza | قَائِل, قَائِم |
| i'lal in إفعال، انفعال، افتعال، استفعال only — not in فعّل، فاعل، تفعّل، تفاعل | تَصَوَّرَ / يَتَصَوَّرُ conjugated as sound, وَقَّرَ keeping its و |
| a final و past the third letter becomes ي | اِدَّعَى and its ism fa'il مُدَّعٍ |
| a kasra on a final weak letter is dropped as heavy | تَخْلِينَ, تَدَّعِينَ |

Nothing had to be corrected. That is the strongest argument yet for storing
these forms rather than deriving them at build time.

### Balagha: the layer now exists

The Talkhis and the ʿAlaqat documents are rhetoric, not grammar — majaz and its
relations, tashbih, kinaya, the divisions maʿani / bayan / badiʿ. The registry
now carries a fourth group, `balagha`, with five notes drawn from them:
`haqiqa-majaz`, `tashbih`, `istiara`, `kinaya`, `qasr`.

The ʿAlaqat treatise supplies the definitions verbatim, which is why the notes
can quote them rather than paraphrase: majaz is «لفظ مستعمل في غير ما وضع له …
بعلاقة بينهما مع قرينة مانعة عن إرادة الموضوع له», kinaya is «لفظ مستعمل في لازم
ما وضع له بلا قرينة مانعة» — and that last clause, *without* a blocking clue, is
the whole difference between the two.

Every note anchors to text already in the corpus. That was the argument for the
layer: the stories had been doing rhetoric all along — «be to him as you are to
fire», «laughter kills the heart», «beasts are what get called from behind» —
and the app had nothing to say about it. Only maʿani and bayan are covered;
badiʿ is still untouched.

## Fifth batch — the 35 babs, and a fiqh text with no Arabic in it

| File | Source | Status |
|---|---|---|
| `sarf-35-bab-tablosu.txt` | إلمي صرفك بابلرى — the complete 35-bab taxonomy: wazn, mawzun, ʿalāmat, binā and a sample sentence for each | → `thulathi-mujarrad-babs`, and the meanings in `augmented-babs` |
| `misal-kaideleri-mesnedli.txt` | the mithal rules again, this time **with page citations** (Marah al-Arwah 83-84, ʿIzzi 148-150, Maqsud 183/205, Mulakhkhas 66) | → citations added to `mithal-verbs`; **corrected an error** (see below) |
| `buyu-tarifler-turkish.txt` | بيوع بحثى تعريفلر — Turkish definitions for the chapter on sales, then nikah | → the `kitab-al-buyu` story (see below) |
| `irab-taksimat-turkish.txt` | i'rab taxonomy in Turkish: mamul majrur/majzum, i'rab by haraka/harf/hazf, lafzi/taqdiri/mahalli, and the table of case-marks by noun class | headers extracted; **the table cells did not survive** — the Word table structure defeats the stream reader. Re-supplying as `.docx` or PDF would recover it |

### A correction the citations forced

`mithal-verbs` said the asl of عِدَة was وِعْدًا. The mesnedli copy gives وِعْدَة —
which is the only reading consistent with the rule, since the rule is about the
وزن فِعْلَة. Fixed, with the page reference. Two copies of the same ruleset
disagreed and the one carrying citations was right; that is an argument for
preferring sources that cite.

### The Buyu' document has no Arabic in it

It is a Turkish definition list — «Beyi: karşılıklı rıza ile bir malı başka bir
mal ile değiştirmektir» — covering bay', the three khiyars, murabaha, tawliya,
wadi'a, musawama, riba, salam, sarf, rahn, hajr, iqrar, ijara, shuf'a, the four
sharikas, mudaraba, wakala, kafala, hawala, sulh, hiba, waqf, ghasb, wadi'a,
'ariya, laqit, luqata, mafqud, ibaq, ma'dhun, ihya' al-mawat, muzara'a, and then
a nikah section.

To make a story out of it the Arabic had to be supplied. Each ta'rif in
`kitab-al-buyu` is the **received wording** of the standard Hanafi definition the
Turkish is translating — chiefly al-Quduri's Mukhtasar and al-Marghinani's
Hidaya, with the Mecelle (art. 105) behind the definition of bay'. Where the two
diverge the received wording wins: the source's havale definition names the
creditor's dhimma, which is a slip, so نَقْلُ الدَّيْنِ مِنْ ذِمَّةٍ إِلَى ذِمَّةٍ
was not used at all rather than reproduce it. The manifest states all of this,
and adds that these are teaching definitions for reading practice, not a fatwa.

The nikah section of the document is left for a later story.

## Turkish i'rab tables and the edat (question) test — added 2026-07-28

Five `.doc` uploads, decoded utf-16-le from the WordDocument stream:

| file | contents |
|---|---|
| `edatlar-irab-soru-testi.txt` | **the question test** — which Turkish interrogative each i'rab role answers |
| `amil-tablolari-turkce.txt` | the 'amil tables: 20 huruf jarr, inna's 8 sisters, ma/la mushabbaha bi-laysa, the 4 nawasib |
| `mamul-tablolari-turkce.txt` | the 15 jawazim, 'amil qiyasi (9), 'amil ma'nawi (2), the mansubat (13) |
| `irab-taksimat-tablolari-turkce.txt` | majrur, majzum, i'rab bi hasab al-dhat (haraka / harf / hazf), the five tawabi' |
| `kafiya-turkce-sual-cevap.txt` | al-Kafiya in Turkish question-and-answer form |

`edatlar` is the one that changed the app. It records the Ottoman madrasah's own
answer to *how do I know which i'rab this is?* — you ask which question the word
answers. Fa'il answers «Ne? Kim?»; maf'ul fih answers «Nerede? Ne zaman?»; hal
answers «Ne olduğu halde?». It is now the `question` field on eleven nahw notes.

The device works in Turkish because Turkish case endings line up with Arabic's.
The English in those notes is therefore a **functional equivalent, not a
translation** — English has no cases to line up, so «Neyi?» and «Neye?» both
come out as some form of "what", and the note says so rather than pretending the
mapping is exact.

One line of the maf'ul fih entry is damaged in the original by binary noise
(`... kadar, Ne zamana kadar`). Only the interrogatives that read cleanly were
transcribed; the fragment was left out rather than guessed at.

## The 2026-07-29 uploads

| file | contents |
|---|---|
| `kafiya-internet-digest.txt` | a compact modern-Turkish Kafiya digest: murab/mebni, gayr-ı munsarıf, precedence and hazf rules, tenâzu, mef'ul types, ef'âl-i kulûb/nâkısa/mukârebe, and the full particle taxonomy |
| `emali-qasida-ottoman.txt` | Bed' al-Amali (Siraj al-Din al-Ushi) verse by verse, with an Ottoman-Turkish word-by-word parse, translation and Q&A after each verse |

The digest closed the canon audit. The amil table's mystery `الا` in the إنّ
row is أَلَا التنبيه — it habitually stands directly before إِنَّ (أَلَا إِنَّ
زَيْدًا قَائِمٌ), which explains its seat in that row, and it governs nothing
itself (`huruf-tanbih` says so). «Manayı Fiil» among the governors is the
digest's third amil of hal — «mana fiildir, هذا زيد قائما gibi» — now
`mana-al-fil`. With those two, `check_canon.py --strict` reports 81/81.

The Emali file is future story material, not yet content: the Arabic verses
are the received qasida text (good), but the commentary is Ottoman Turkish in
Arabic script and must be converted to modern Turkish — and the verse i'rab
authored from scratch — before any of it faces a reader.

## The 2026-10-01 uploads — seven PDFs, read cover to cover

| file | contents |
|---|---|
| `avamil-dersi-servet-hayma-2023.txt` | Servet Hayma's 44-page «Avâmil dersi» (İhtisas Okulu, 24 Jan 2023): Birgivī's 60 ʿāmil / 30 maʿmūl / 10 iʿrāb tree taught through the «İ'rab Mağazası» metaphor (Müşteri = the word kind, Beden = the sign, Endam = the maʿmūl seat, Etki eden = the ʿāmil), the nine declension classes with their tam/nakıs sign tables, taqdīrī iʿrāb's three obstacles (teazzür / istiskal / münasebet), the mabnī lists, the 14 sentence kinds with and without a maḥall, the «AJAN EN» mnemonic for the hidden أن |
| `serhul-mugni-ders-notlari-kisa-1.txt` | 96 pages of Şerhu'l-Muğnî lesson notes in modern Turkish: the ism in 15 kinds, the six nouns, ghayr munṣarif's nine causes, the munādā's seven rulings, the 17 lāzim-mabnī ẓarfs, taṣghīr and nisba, jamʿ qilla, the nawāsikh with muqāraba/rajāʾ/shurūʿ, the 20 jarr letters, the 24-row sarf table |
| `izzi-sarf-grafikleri.txt` | 48 infographic pages on al-ʿIzzī fī al-taṣrīf: the verb's divisions, the six bābs, the mazīd wazns, majhūl/amr formation as numbered steps, the iftiʿāl ibdāl, nūn al-tawkīd by person (اِذْهَبْنَانِّ, لَا تَخْشَوُنَّ), the three idghām rulings (wājib / jāʾiz لَمْ يَمْدُدْ ~ يَمُدَّ / mumtaniʿ مَدَدْتُ), the weak classes |
| `izhar-al-asrar-matn-lithograph.txt` | **the Arabic matn of Birgivī's Iẓhār al-Asrār**, transcribed page by page (printed ٨٤–١٦٠ of an Ottoman majmūʿa lithograph, 77 scanned pages at 160 dpi) from the large framed text; the ḥāshiya in the margins is left untranscribed. This is the first clean, continuous Arabic Iẓhār on the shelf: `izhar-full-corrected.txt` carries the matn only inside Ottoman commentary, and `izhar-tercume-full.txt`'s inline Arabic is RTL-garbled. Spellings as printed (ثلثة، الصلوة) |
| `nahiv-kafiye-ozeti-turkce.txt` | a 14-page Turkish Kâfiye summary keyed to the printed matn by (sahife, satır): the nine ghayr-munṣarif causes each with its condition, the four-and-four precedence rules, tanāzuʿ, the mafʿūl muṭlaq's seven qiyāsī ʿāmil-deletions, the mustathnā's four wājib-naṣb seats, the five pronoun sets, the الذي-khabar conditions, maʿrifa's six ranks, the ʿamal conditions of the derived nouns, the hidden-أن and hidden-إن seats, inna's kasra/fatḥa seats, tanwīn's five kinds |
| `qisas-al-nabiyyin-nadwi-leveling-notes.txt` | Nadwī's «قصص النبيين للأطفال» vols. 1–2 (Karachi scans): the author's prefaces paraphrased (delight, clarity, ease, nothing false; pupils made to retell, recite and recall) and two short measured specimens of the opening pages as calibration points for Qissa's own level ramp. Written before the owner's word of 25 December 2026: since then parts 1, 2 and 4 of the book stand on the shelf (`qisas-al-nabiyyin-1`, `-2`, `-4`) on his statement of permission; no written document of it has been seen, and each package says so. This file itself holds no story |

What the Iẓhār matn settles: Birgivī's own words for the three bābs the
whole Ottoman nahw curriculum hangs on — the ʿāmil (sixty: the twenty jarr
letters, the eight inna-sisters, مَا and لَا, the four nawāṣib, the five jawāzim …
the nine qiyāsī and the two maʿnawī), the maʿmūl (thirty: nine marfūʿ, thirteen
manṣūb, two majrūr, one majzūm, five tawābiʿ), and the iʿrāb (ten signs in four
cross-cutting divisions: by essence, by seat, by kind, by quality lafẓī /
taqdīrī / maḥallī, with the seven taqdīrī seats and the two maḥallī seats
enumerated, then the mabnī with its wājib and jāʾiz lists). Every «sixty / thirty
/ ten» count the Avâmil lecture and the AVAMIL100 panel use is now backed by the
received text rather than by a Turkish table.

The Avâmil lecture is the wave-26 tutoring reference: its «İ'rab Mağazası»
(the shop where a word comes in as a customer, the ʿāmil fits it with a body,
the maʿmūl seat is its figure, the sign is the garment) is exactly the per-
sentence card the engines can fill from their own verdicts, which is why it
became the IrabShop tutor rather than a note. The İzzî graphics are the sarf
engine reference for the same wave: its nūn al-tawkīd and idghām rules are
stated as decision tables, which is the shape an engine wants.

**`tasrif-al-izzi-src.txt`** (wave 165) — the matn of al-Zanjānī's «تَصْرِيفُ الْعِزِّيِّ» (d. 655 AH), read from the
page images of the owner's two scans (pp. 49–102 of the print): the classical matn only — nothing of the modern
editor's introduction, headings or footnotes, and neither the copyist's colophon nor the poem after it. The
vowelling, the punctuation and the division into nineteen chapters are ours; «يَعْتَلُّ» is read active where the
print vowels the passive. It is the source of `content/samples/tasrif-al-izzi` (see `tools/authoring/izzi/`).

**`shudhur-al-dhahab-src.txt`** (wave 166) — the matn of Ibn Hishām al-Anṣārī's «شُذُورُ الذَّهَبِ فِي مَعْرِفَةِ كَلَامِ
الْعَرَبِ» (d. 761 AH), part one, read from the page images of the owner's scan of the author's own SHARḤ (pp. 31–93
of the print): only the passages the author opens with «قُلْتُ» — the matn — without that word; nothing of his
sharḥ («وَأَقُولُ …»), and nothing of the modern editor's preface, biographies, headings or footnotes. The vowelling,
the punctuation, the «…» around examples and āyāt, and the division into seven chapters are ours. Two readings the
matn's own argument needs are kept as printed: «تُحَاجُّونِي» with one nūn (p. 90) and «مَنْ يَتَّقِي» with its yāʾ
(p. 92). The scan ends inside «بَابُ الْبِنَاءِ» (p. 99), so that chapter is not in the file. It is the source of
`content/samples/shudhur-al-dhahab` (see `tools/authoring/shudhur/`).

**Part two** (2026-11-18, appended to the same file under its own header) — printed pp. 100–375 of the same edition,
from the owner's three further scans (image-only PDFs): bābs 8–50, from البناء through the marfūʿāt, the manṣūbāt, the
majrūrāt and the jawāzim to عمل الفعل. Matn only, as above, but here the harakāt are ONLY those the page prints (many
particles stand bare) — nothing was vowelled from memory; `[?…]` marks the three words not read with certainty, and every
āya carries a `# VERSE-CHECK` line naming where its reference came from (eight have none in the edition). Pages 94–99
are in the first scan and not yet transcribed. **`shudhur-al-dhahab-qawaid.jsonl`** is NOT matn: 210 rules a learner must
know, one per line, drawn from the author's sharḥ on those pages (`bab`, `page`, `rule_ar` — quoted only where read with
certainty, else a close paraphrase — `rule_en`, `rule_tr` in the madrasa register, the page's own examples with the
transcriber's full vowelling, and an `engine_hint`). It is the input of the engine triage and of new grammar notes; a
rule enters the app only through a note or an engine rule with its own smoke check.

**`siyar-abi-hanifa-src.txt`** (2026-11-19) — six passages of al-Dhahabī's entry on Imam Abū Ḥanīfa al-Nuʿmān ibn Thābit
(no. 163) in «سير أعلام النبلاء» by Shams al-Dīn Muḥammad ibn Aḥmad al-Dhahabī (d. 748 AH), in the edition al-Maktaba
al-Shāmila names «ط الرسالة» (Muʾassasat al-Risāla), book 10906, vol. 6, printed pp. 390, 391, 394, 395, 399, 401, 403.
Fetched 2026-11-19 from https://shamela.ws/book/10906/4640, /4641, /4644, /4645, /4649, /4651 and /4653 (the running
page of the site, not the printed page; the entry runs /4640–/4653). One block per Shamela page, each holding only the
contiguous span the package uses, copied exactly as the page gives it — the edition's own partial vowelling, its
spelling and punctuation, nothing normalised or corrected; the editor's footnotes are not copied. It is the source of
`content/samples/siyar-abi-hanifa` (see `tools/authoring/author_siyar_abi_hanifa.py`, whose manifest attribution lists
the two vowelling layers and everything left out between the spans).

**`muallaqat-zuhayr-src.txt`** (2026-11-19) — the Shamela pages behind `content/samples/muallaqat-zuhayr`, the Muʿallaqa
of Zuhayr ibn Abī Sulmā given WHOLE (all 62 verses of al-Zawzanī's recension), in three groups. (A) Ibn Qutayba (d. 276
AH), «الشعر والشعراء», the edition al-Maktaba al-Shāmila names «دار الحديث، القاهرة، 1423 هـ», book 23785, the entry
«زهير بن أبى سلمى», vol. 1 p. 144 (§§ 212–213 are the span used as chapter 1): https://shamela.ws/book/23785/137.
(B) al-Zawzanī (d. 486 AH), «شرح المعلقات السبع», the edition Shamela names «دار إحياء التراث العربي، ط 1، 1423 هـ /
2002 م», book 11253, «معلقة زهير», printed pp. 133–152 — the verse text, order and count of the package, with his
commentary on every verse: https://shamela.ws/book/11253/143 through /162. (C) Muḥammad ʿAlī Ṭāhā al-Durra, «فتح الكبير
المتعال إعراب المعلقات العشر الطوال», the edition Shamela names «مكتبة السوادي، جدة، ط 2، 1409 هـ / 1989 م», book 151017,
vol. 2 pp. 271–364 — the iʿrāb of the whole ode (his recension orders and counts the verses differently and has three
verses al-Zawzanī does not), used as a CHECK on every token's line and as the second witness for the verse text:
https://shamela.ws/book/151017/808 through /901. Fetched 2026-11-19; `/book/<id>/<n>` is the site's running page, the
block header gives the printed volume and page. One block per page, the whole page exactly as the site gives it — the
edition's own partial vowelling, its typos and the editors' footnotes untouched; nothing normalised. See
`tools/authoring/author_muallaqat_zuhayr.py`, whose manifest attribution lists the two vowelling layers, the verse
numbers of every chapter and every place where the edition's print was departed from, with its witness.

**`muallaqat-imri-al-qays-src.txt`** (2026-11-19) — the Shamela pages behind `content/samples/muallaqat-imri-al-qays`, the
Muʿallaqa of Imruʾ al-Qays given WHOLE (all 81 verses of al-Zawzanī's recension), in four groups. (A) Ibn Qutayba (d. 276
AH), «الشعر والشعراء», the edition al-Maktaba al-Shāmila names «دار الحديث، القاهرة، 1423 هـ», book 23785, the entry on
Imruʾ al-Qays, vol. 1 pp. 108–112 (p. 109 holds the span used as chapter 1, «فبلغه مقتل أبيه … حتّى يثأر بأبيه»; the
others bear on the khabar and on his similes): https://shamela.ws/book/23785/101, /102, /104, /105. (B) al-Zawzanī (d.
486 AH), «شرح المعلقات السبع», the edition Shamela names «دار إحياء التراث العربي، ط 1، 1423 هـ / 2002 م», book 11253,
«معلقة امرئ القيس», printed pp. 35–78 — the verse text, order and count of the package, with his commentary on every
verse: https://shamela.ws/book/11253/46 through /89. (C) Muḥammad ʿAlī Ṭāhā al-Durra, «فتح الكبير المتعال إعراب المعلقات
العشر الطوال», the edition Shamela names «مكتبة السوادي، جدة، ط 2، 1409 هـ / 1989 م», book 151017, vol. 1 pp. 23–162 —
the iʿrāb of the whole ode (his recension orders and counts the verses differently: 92 verses), used as a CHECK on every
token's line and as a witness for the verse text: https://shamela.ws/book/151017/22 through /161. (D) al-Khaṭīb
al-Tibrīzī (d. 502 AH), «شرح القصائد العشر», the edition Shamela names «إدارة الطباعة المنيرية، 1352 هـ», book 37488,
printed pp. 16–54 — a fully vowelled second witness, cited wherever a slip of the e-text is corrected or a bare vowel
is supplied: https://shamela.ws/book/37488/15 through /53. Fetched 2026-11-19; `/book/<id>/<n>` is the site's running
page, the block header gives the printed volume and page. One block per page, the whole page exactly as the site gives
it — the edition's own partial vowelling, its typos and the editors' footnotes untouched; nothing normalised. See
`tools/authoring/author_muallaqat_imri_al_qays.py`, whose manifest attribution lists the two vowelling layers, the verse
numbers of every chapter, every correction with its witness, and the basis of every figure of balāgha.

**`muhammad-ibn-zayd-wa-al-umawi-src.txt`** and **`muhammad-ibn-zayd-wa-al-umawi-witness.txt`** (2026-11-19) — the ḥikāya
of Muḥammad ibn Zayd al-ʿAlawī, the Dāʿī in Ṭabaristān, and the Umayyad (with the story inside it of Muḥammad ibn Hishām
ibn ʿAbd al-Malik, al-Manṣūr's jewel and Muḥammad ibn Zayd ibn ʿAlī), from «المستجاد من فعلات الأجواد» by al-Muḥassin ibn
ʿAlī al-Tanūkhī (d. 384 AH). EDITION as al-Maktaba al-Shāmila names it: book 768, whose card names NO edition — «الكتاب
مرقم آليا غير موافق للمطبوع», text «نقلا عن موقع الوراق»; the page numbers are Shamela's running pages, not the print's.
Fetched 2026-11-19 from https://shamela.ws/book/768/42 (from «[حكاية] حدث القاضي أبو القاسم علي بن المحسن…») and
https://shamela.ws/book/768/43 (to «…وجاؤوه بكتاب بسلامته»). The `-src` file holds only this ḥikāya, one block per Shamela
page, exactly as the page gives it: UNVOWELLED, its slips untouched («الخاج», «فقال إليه رجل», «أمن أيهم», «بهاذ»,
«للحسنين», «وهذا يعنيه», «وإنه مأخوذ», «محمد بم زيد», the broken «امضيا به معه بعد من المسجد قال له»). The `-witness`
file is the SECOND WITNESS those slips are mended against, and nothing more: the same story in al-Tanūkhī's «الفرج بعد
الشدة», which the text itself cites — ed. ʿAbbūd al-Shāljī, Dār Ṣādir, Beirut 1398/1978, vol. 2, pp. 334–337 (Shamela book
12828, card «ترقيم الكتاب موافق للمطبوع»), https://shamela.ws/book/12828/640–643, whole pages with the site's partial
vowelling untouched. The Qurʾānic phrase in the dialogue (al-Anʿām 124) was checked on Tafsīr al-Jalālayn,
https://shamela.ws/book/12876/1083 («{الله أعلم حيث يجعل رسالاته} بالجمع والإفراد»). It is the source of
`content/samples/muhammad-ibn-zayd-wa-al-umawi` (see `tools/authoring/author_muhammad_ibn_zayd_wa_al_umawi.py`, whose
manifest attribution lists every correction `was → now`, the readings kept against the witness, and the vowels left for
the scholar — the e-text being bare, every vowel in the package is editorial).

**`siyar-ibn-al-mubarak-src.txt`** (2026-11-19) — four passages (six chapter spans) of al-Dhahabī's entry on ʿAbd Allāh ibn
al-Mubārak (no. 112) in «سير أعلام النبلاء» by Shams al-Dīn Muḥammad ibn Aḥmad al-Dhahabī (d. 748 AH), in the edition
al-Maktaba al-Shāmila names «ط الرسالة» (Muʾassasat al-Risāla), book 10906, vol. 8, printed pp. 378, 379, 384, 385, 386, 387.
Fetched 2026-11-19 from https://shamela.ws/book/10906/5504, /5505, /5510, /5511, /5512 and /5513 (the running page of the
site, not the printed page; the entry runs /5504–/5549). One block per Shamela page and chapter, each holding only the
contiguous span the package uses, copied exactly as the page gives it — the edition's own partial vowelling, its spelling,
punctuation and footnote marks, nothing normalised or corrected; the editor's footnotes are not copied. It is the source of
`content/samples/siyar-ibn-al-mubarak` (see `tools/authoring/author_siyar_ibn_al_mubarak.py`, which checks every chapter
against this file letter by letter and whose manifest attribution lists the two vowelling layers, the one correction and
everything left out between the spans). **`siyar-ibn-al-mubarak-witness.txt`** (2026-11-19) holds the witness lines: the
Risāla edition's own 8/381 (https://shamela.ws/book/10906/5507) and Ibn Kathīr, «البداية والنهاية», the edition Shamela
names «ت التركي», book 4445, 13/610–611 (https://shamela.ws/book/4445/8278, /8279) — the witnesses for the one correction
«خُوَارِزْميَّةٌ» → «خُوَارِزْمِيَّةً» and for the kept reading «لَا مُلْكَ هَارُونَ»; and the same passages in «سير أعلام النبلاء»
«ط الحديث» (Dār al-Ḥadīth), book 22669, 7/365, 368, 369 (https://shamela.ws/book/22669/3930, /3933, /3934), which differ
from the Risāla text in one word («يطعمهم» for «وَيُطعِمُهُم»).

**`siyar-al-shaykh-al-mufid-src.txt`** (2026-11-19) — the WHOLE of al-Dhahabī's entry no. 213, «الشيخ المفيد محمد بن محمد بن
النعمان البغدادي», in «سير أعلام النبلاء» by Shams al-Dīn Muḥammad ibn Aḥmad al-Dhahabī (d. 748 AH), in the edition
al-Maktaba al-Shāmila names «ط الرسالة» (Muʾassasat al-Risāla), book 10906, vol. 17, printed pp. 344–345. Fetched 2026-11-19
from https://shamela.ws/book/10906/10755 (17/344, the heading and the body) and https://shamela.ws/book/10906/10756
(17/345, to «يُكْنَى أَبَا عَبْدِ اللهِ.», where entry no. 214 begins) — the running page of the site, not the printed page.
One block per Shamela page, copied exactly as the page gives it — the edition's own partial vowelling, its spelling and
punctuation, the entry number, the star of the heading and the footnote marks, nothing normalised or corrected; the
editor's footnotes themselves are not copied. It is the source of `content/samples/siyar-al-shaykh-al-mufid` (see
`tools/authoring/author_siyar_al_shaykh_al_mufid.py`, whose manifest attribution lists the two vowelling layers; the
package holds the entire entry, in three adjacent spans).

- `muallaqat-antara-src.txt` — (1) Ibn Qutayba, al-Shiʿr wa-l-shuʿarāʾ (Dār al-Ḥadīth, Cairo, 1423 AH), shamela.ws/book/23785/236–238 (1/243–245, § 419); (2) al-Zawzanī, Sharḥ al-Muʿallaqāt al-sabʿ (Dār Iḥyāʾ al-Turāth al-ʿArabī, 1423/2002), shamela.ws/book/11253/268–288 (pp. 245–265); (3) Muḥammad ʿAlī Ṭāhā al-Durra, Fatḥ al-Kabīr al-Mutaʿāl: Iʿrāb al-Muʿallaqāt al-ʿashr al-ṭiwāl (Maktabat al-Sawādī, Jeddah, 2nd ed., 1409/1989), shamela.ws/book/151017/670–803 (2/131–264). Fetched 2026-11-19. One block per Shamela page (158 blocks), verbatim. Used for the package `muallaqat-antara`.

- `muallaqat-labid-src.txt` — Ibn Qutayba (d. 276 AH), «الشعر والشعراء», edition as Shamela names it: دار الحديث، القاهرة، ١٤٢٣ هـ (book 23785). Pages https://shamela.ws/book/23785/259 and /260 (vol. 1 pp. 266–267). Used: § 469, whole. Fetched 2026-11-19.
- `muallaqat-labid-zawzani.txt` — al-Zawzanī (d. 486 AH), «شرح المعلقات السبع», edition as Shamela names it: دار إحياء التراث العربي، ١٤٢٣ هـ / ٢٠٠٢ م (book 11253). Pages https://shamela.ws/book/11253/183 … /214 (pp. 171–202, all 88 verses with the commentary). Fetched 2026-11-19.
- `muallaqat-labid-durra.txt` — Muḥammad ʿAlī Ṭāhā al-Durra, «فتح الكبير المتعال إعراب المعلقات العشر الطوال», مكتبة السوادي، جدة، ط ٢، ١٤٠٩ هـ / ١٩٨٩ م (book 151017). Pages https://shamela.ws/book/151017/548 … /664 (vol. 2 pp. 7–123, 89 verses). Fetched 2026-11-19.

- `muallaqat-tarafa-src.txt` — Ibn Qutayba, «الشعر والشعراء», Dār al-Ḥadīth, Cairo 1423 AH, shamela.ws/book/23785 pp. 175–179 (the entry on Ṭarafa, 1/182 §§295–296); and al-Zawzanī, «شرح المعلقات السبع», Dār Iḥyāʾ al-Turāth al-ʿArabī, 1st ed. 1423/2002, shamela.ws/book/11253 pp. 99–130 (printed pp. 89–120). In this e-text, Shamela page 107 repeats page 108, so printed p. 97 (vv. 21–22 and most of the commentary on vv. 20–22) is missing; those two verses are given from al-Tibrīzī and al-Durra. Fetched 2026-11-19.
- `muallaqat-tarafa-durra.txt` — Muḥammad ʿAlī Ṭāhā al-Durra, «فتح الكبير المتعال إعراب المعلقات العشر الطوال», Maktabat al-Sawādī, Jidda, 2nd ed. 1409/1989, shamela.ws/book/151017 pp. 162–318 (120 verses in his numbering, verse text unvowelled). Fetched 2026-11-19.
- `muallaqat-tarafa-tibrizi.txt` — al-Khaṭīb al-Tibrīzī, «شرح القصائد العشر», shamela.ws/book/37488 pp. 54–99, fully vowelled. Fetched 2026-11-19.

- `muallaqat-amr-ibn-kulthum-src.txt` — Ibn Qutayba, «الشعر والشعراء», دار الحديث، القاهرة، ١٤٢٣ هـ (Shamela book 23785), https://shamela.ws/book/23785/221 to /223 (vol. 1 pp. 228–230, §§ 385–389). Used: § 385, from «وقد كان أمر عمرو بن هند أمه» to «وساروا نحو الجزيرة». Fetched 2026-11-19.
- `muallaqat-amr-ibn-kulthum-zawzani.txt` — al-Zawzanī, «شرح المعلقات السبع», دار إحياء التراث العربي، ١٤٢٣ هـ / ٢٠٠٢ م (book 11253), https://shamela.ws/book/11253/232 to /252 (pp. 215–235, all 103 verses with the commentary). Fetched 2026-11-19.
- `muallaqat-amr-ibn-kulthum-durra.txt` — Muḥammad ʿAlī Ṭāhā al-Durra, «فتح الكبير المتعال إعراب المعلقات العشر الطوال», مكتبة السوادي، جدة، ط ٢، ١٤٠٩ هـ / ١٩٨٩ م (book 151017), https://shamela.ws/book/151017/319 to /447 (vol. 1 pp. 323–453, 118 verses with مفردات / معنى / إعراب). Fetched 2026-11-19.

- `muallaqat-al-harith-src.txt` — (A) Ibn Qutayba (d. 276 AH), «الشعر والشعراء», دار الحديث، القاهرة، ١٤٢٣ هـ (book 23785), https://shamela.ws/book/23785/186–187 (vol. 1 pp. 193–194, entry «الحارث بن حلزة اليشكرى», §§ 319–322; used: § 319 whole). (B) al-Zawzanī (d. 486 AH), «شرح المعلقات السبع», دار إحياء التراث العربي، ١٤٢٣ هـ / ٢٠٠٢ م (book 11253), https://shamela.ws/book/11253/289–307 (pp. 267–286: the poet's notice and all 82 verses with the commentary). Fetched 2026-11-19.
- `muallaqat-al-harith-durra.txt` — Muḥammad ʿAlī Ṭāhā al-Durra, «فتح الكبير المتعال إعراب المعلقات العشر الطوال», مكتبة السوادي، جدة، ط ٢، ١٤٠٩ هـ / ١٩٨٩ م (book 151017), https://shamela.ws/book/151017/448–546 (vol. 1 p. 455 – vol. 2 p. 4: the ode in 86 verses in another order, with مفردات / معنى / إعراب). Fetched 2026-11-19.

- `insaf-ibn-al-anbari-src.txt` — (v339-I) Abū al-Barakāt Ibn al-Anbārī (d. 577 AH), «الإنصاف في مسائل الخلاف بين النحويين البصريين والكوفيين», with Muḥammad Muḥyī al-Dīn ʿAbd al-Ḥamīd's ḥāshiya «الانتصاف من الإنصاف», المكتبة العصرية، ط ١، ١٤٢٤ هـ / ٢٠٠٣ م (Shamela book 7362), https://shamela.ws/book/7362/1 to /677 (vol. 1 = Shamela pp. 1–337, printed pp. 5–343; vol. 2 = Shamela pp. 338–677, printed pp. 349–688). Fetched 2026-11-26, one page at a time. Taken: every page's text as Shamela gives it, HTML stripped and whitespace folded, nothing else changed; each page headed `=== p. <shamela> (<vol>:<printed>) ===`, the matn first and the editor's ḥāshiya after `--- hashiya ---`, as the page keeps them. Not taken: Shamela pp. 678–705 (the editor's indexes). Shamela pp. 335–337 are vol. 1's table of contents and are kept in the file but skipped by the extraction. Used for `content/rules/insaf_masail.json` (121 masāʾil: 118 + the three «زيادة ثلاث مسائل في بعض النسخ»), cut by script; every `_ar` field there is a substring of this file (smoke check v339).

## Received 2026-11-26 from the owner (four Shamela books; built by `tools/sources/shamela_src.py` from pages fetched one at a time — text as Shamela gives it, HTML stripped, page-marked `=== p. <shamela page> (<vol>:<printed page>) [<section>] ===`, matn then «--- hashiya ---»). Nothing is used in the app yet. (v348-F: the three commentaries — Shaykhzāde, Ibn Mālik, al-Raḍī — now feed `content/rules/ilal.json`, 90 reasons cut verbatim by `tools/ilal/`; see research/commentary-coverage-2026-11-27.md.)

- `sharh-qawaid-al-irab-shaykhzade-src.txt` — Muḥammad b. Muṣṭafā al-Qūjawī, Shaykhzāde (d. 950 AH), «شرح قواعد الإعراب لابن هشام», دراسة وتحقيق إسماعيل إسماعيل مروة، دار الفكر المعاصر (بيروت) / دار الفكر (دمشق)، ط ١، ١٤١٦ هـ / ١٩٩٥ م (Shamela book 19236), https://shamela.ws/book/19236/1–203 (whole). A FEEDER: the commentary on the matn the app already holds (`qawaid-al-irab-ibn-hisham-matn.txt`) — its reasons (taʿlīl) for each ruling.
- `fasl-al-maqal-bakri-src.txt` — Abū ʿUbayd al-Bakrī (d. 487 AH), «فصل المقال في شرح كتاب الأمثال» (on Abū ʿUbayd al-Qāsim b. Sallām's Kitāb al-Amthāl), تحقيق إحسان عباس، مؤسسة الرسالة، بيروت، ط ١، ١٩٧١ م (Shamela book 1025), https://shamela.ws/book/1025/1–530 (whole, with the editor's introduction). STORIES: the proverbs with their tales.
- `sharh-al-shafiya-radi-src.txt` — Raḍī al-Dīn al-Astarābādhī (d. 686 AH), «شرح شافية ابن الحاجب», with ʿAbd al-Qādir al-Baghdādī's (d. 1093 AH) «شرح شواهده», تحقيق محمد نور الحسن، محمد الزفزاف، محمد محيي الدين عبد الحميد (Shamela book 21567), https://shamela.ws/book/21567/1–1542 (whole). A FEEDER for the ṣarf engines and notes.
- `sharh-al-kafiya-al-shafiya-ibn-malik-src.txt` — Ibn Mālik (d. 672 AH), «شرح الكافية الشافية», تحقيق عبد المنعم أحمد هريدي، جامعة أم القرى، مكة المكرمة، ط ١، ١٤٠٢ هـ / ١٩٨٢ م، ٥ أجزاء (the last is indexes) (Shamela book 12024), https://shamela.ws/book/12024/1–2235 (whole). A FEEDER for naḥw and ṣarf (the naẓm «الكافية الشافية» with its author's commentary).
- NOT received: https://archive.org/details/20200404_20200404_0403 — the host is not reachable from the build machine; title unknown.

## Received 2026-11-26 (evening) from the owner (three Shamela books; built by `tools/sources/shamela_src.py` the same way). Nothing is used in the app yet.

- `sharh-ibn-aqil-src.txt` — Ibn ʿAqīl (d. 769 AH), «شرح ابن عقيل على ألفية ابن مالك», تحقيق محمد محيي الدين عبد الحميد (with his ḥāshiya «منحة الجليل بتحقيق شرح ابن عقيل» under «--- hashiya ---» in the first two volumes: the iʿrāb of the verses and the shawāhid), دار التراث، القاهرة، ط ٢٠، ١٤٠٠ هـ / ١٩٨٠ م، ٤ أجزاء (Shamela book 9904), https://shamela.ws/book/9904/1 to /1329 — whole. The owner: «so important a naḥw resource — feeder, automatable».
- `al-khasais-ibn-jinni-src.txt` — Abū al-Fatḥ ʿUthmān Ibn Jinnī (d. 392 AH), «الخصائص», تحقيق محمد علي النجار، الهيئة المصرية العامة للكتاب، ط ٤، ٣ أجزاء (Shamela book 9986), https://shamela.ws/book/9986/1 to /1357 — whole (the last pages are indexes). The owner: «particularly al-Khaṣāʾiṣ is so important: it must be both feeder and story / text».
- `al-iqtirah-suyuti-src.txt` — Jalāl al-Dīn al-Suyūṭī (d. 911 AH), «الاقتراح في أصول النحو وجدله», حققه وشرحه محمود فجال (his commentary «الإصباح في شرح الاقتراح» is the «--- hashiya ---» part — the EDITOR's words, not al-Suyūṭī's), دار القلم، دمشق، ط ١، ١٤٠٩ هـ / ١٩٨٩ م (Shamela book 14246), https://shamela.ws/book/14246/1 to /405 — whole.
## The proverbs' shelf (v348-A) — passages cut from `fasl-al-maqal-bakri-src.txt`, and their witnesses

Each `mathal-<slug>-src.txt` is the exact passage of al-Bakrī's «فصل المقال» (Shamela 1025) that the package `content/samples/mathal-<slug>`
carries, cut verbatim from the matn (headers and ḥāshiya removed) and saved before authoring; the package's script is
`tools/authoring/author_mathal_<slug>.py`. The whole book's proverbs are indexed by `tools/sources/amthal_index.py` into
`content/rules/amthal_index.json`. A witness file holds the second text a correction was made against, and nothing else is corrected:
- `mathal-sabaqa-al-sayf-al-adhal-witness.txt` — Abū ʿUbayd, «كتاب الأمثال» (ed. Qaṭāmish, Dār al-Maʾmūn 1980), Shamela 135 pp. 29–30 (printed 61–62).
- `mathal-wafaqa-shannun-tabaqah-witness.txt` — al-Maydānī, «مجمع الأمثال», Shamela 12929 p. 4439 (2:359, § 4340).
- `mathal-kilahuma-wa-tamran-witness.txt` — al-Maydānī, «مجمع الأمثال», Shamela 12929 p. 3163 (2:151, § 3079).
Three more corrections rest on the edition's own apparatus or the book itself, as each manifest says (al-Zabbāʾ, p. 436 n. 2; «سر», p. 346 n. 1;
«المتلمس», p. 203 n. 1 and the book's spelling elsewhere; «عند الصباح», the line as al-Bakrī quotes it from Abū ʿUbayd). Fetched 2026-11-26.


### v352-K — readings from al-Khaṣāʾiṣ (`khasais-<slug>-src.txt`)

Each `khasais-<slug>-src.txt` is the exact passage of Ibn Jinnī's «الخصائص» (ed. al-Najjār, Shamela 9986; the whole book is
`al-khasais-ibn-jinni-src.txt`) that the package `content/samples/khasais-<slug>` reads, copied verbatim (matn only, the editor's footnote
numbers left in place, page-marked) before authoring: `al-kalam-wal-qawl` (1:18), `al-lugha` (1:34, the whole bāb), `al-nahw` (1:35),
`al-irab` (1:36), `asl-al-lugha` (1:41–42), `ilal-al-arabiyya` (1:49), `iradat-al-arab` (1:238–239), `shajaat-al-arabiyya` (2:362). One
correction, against the book's own spelling (al-irab: «بالتثينة» → «بالتثنية», cf. 1:35 «كالتثنية»); «يسميه النحويين» (1:18) is kept as printed —
Shamela holds no second edition of the book (author 830 lists only 9986) and no other witness of the line was found.


### v358-T — Ibn Saʿd's «الطبقات الكبرى» (`tabaqat-ibn-sad-src.txt`) and the short accounts cut from it (`tabaqat-<slug>-src.txt`)

- `tabaqat-ibn-sad-src.txt` — Muḥammad ibn Saʿd (d. 230 AH), «الطبقات الكبرى», تحقيق محمد عبد القادر عطا، دار الكتب العلمية، بيروت ١٩٩٠ (Shamela book 1686,
  https://shamela.ws/book/1686), the whole book as Shamela gives it (≈3,100 pages; sections by Shamela page: مقدمة التحقيق 1 · السيرة النبوية 15 · الصحابة 687 ·
  التابعون 1431 · النساء 2670), one block per page `=== p. <shamela page> (<vol>:<printed page>) [<section>] ===`, matn then «--- hashiya ---». Built — and
  re-runnable while pages are missing — by `tools/authoring/tabaqat_src.py` (run with `python3 -I`) from the cached pages; the text is unvowelled except the Qurʾān.
- Each `tabaqat-<slug>-src.txt` is the exact passage (matn only, verbatim, page-marked) the package `content/samples/tabaqat-<slug>` carries, saved before authoring:
  `lastu-bi-khalifat-allah` (3:137), `abu-bakr-fi-al-suq` (3:137), `sakrat-al-mawt` (3:146), `ahad-ahad` (3:175), `innama-ana-habashi` (3:180), `hawl-al-muttala`
  (3:270), `said-ibn-al-musayyib` (5:99), `dhat-al-nitaqayn` (8:196–197). No correction was made in any of them.
## Received 2026-11-27 from the owner (v360-Sh): the whole Sharḥ Shudhūr al-Dhahab as web text

- `sharh-shudhur-al-dhahab-src.txt` — Ibn Hishām al-Anṣārī (d. 761 AH), «شرح شذور الذهب في معرفة كلام العرب», تحقيق عبد الغني الدقر،
  الشركة المتحدة للتوزيع (سوريا) (Shamela book 6969), https://shamela.ws/book/6969/1 to /572 — whole (printed pp. 13–602 of THAT
  edition), matn («قلت / ثمَّ قلت …») and sharḥ («وَأَقُول …»), no ḥāshiya. The owner: «This is Shudhūr's web text version; maybe it can be
  a little bit easier for you to extract automations and rules». Built by `tools/authoring/shamela_src.py` (house format
  `=== p. <shamela page> (<printed page>) [<section>] ===`; the section names are Shamela's coarse table, not the bābs). The
  vowelling is the e-text's mechanical one (case endings mostly absent, hamzas often dropped: «اذا», «الى»): the LETTERS are the witness,
  the vowels are not. **Its printed pages are NOT the owner's print's** (`shudhur-al-dhahab-src.txt`, `shudhur-al-dhahab-qawaid.jsonl`):
  the owner's p. 100 (البناء) is this edition's p. 89, the owner's p. 366 (عمل الفعل) this edition's p. 455; every quote taken from it
  carries this edition's page as `web_page` (and the Shamela page as `shamela`). Used by v360-Sh: the Shudhūr rules made verbatim, the
  unread half (from عمل الفعل, this edition's pp. 455–602) ledgered (`content/rules/toc_shudhur_sharh.json`,
  `coverage_shudhur_sharh.json`). The received matn file is never changed on this text's authority.
### v359-S — al-Nadwī's «السيرة النبوية», one story in parts (`al-sira-al-nabawiyya-nadwi-src.txt`)

- `al-sira-al-nabawiyya-nadwi-src.txt` — Abū al-Ḥasan ʿAlī al-Ḥasanī al-Nadwī (1333–1420 AH), «السيرة النبوية», دار ابن كثير، دمشق–بيروت، ط ١٢،
  ٢٠٠٤، ٧٦٧ ص، تعليق سيد عبد الماجد الغوري (Shamela book 9914), https://shamela.ws/book/9914/1 onward, one cached page per Shamela page,
  built by `tools/authoring/sira_src.py` (house format: `=== p. <shamela page> (<printed page>) [<section>] ===`, matn, then «--- hashiya ---»).
  The owner (2026-11-27): «This is a new story (make it ONE story with many parts; do not cut it into different stories)» and «I do have the
  permission of al-Nadwī. And al-Nadwī bestowed all his Arabic teaching materials of this kind on the whole Islamic world; his family holds no
  copyright.» The package `content/samples/al-sira-al-nabawiyya-nadwi` reads ONLY al-Nadwī's matn: the hashiya, the editor's lineage tree
  (Shamela pp. 146–148, «من إضافات المحقق») and the editor's square-bracketed headings («بين المعقوفتين», his preface p. 2–3) are never authored.
  The e-text carries only the shadda; it is kept, every other vowel is the package's. Re-run the builder when the cache is complete.

**`ibari-sila-src.txt`** (v365-M · sila365, 2026-11-30) — the 13 Shamela pages cited by `content/rules/ibari.json` (set expressions) and
`content/rules/sila.json` (the verb with its preposition), verbatim, one block per page (`tools/authoring/shamela_src.py` over the cached
pages, then `tools/sila365.py` keeps only the cited ones): Ibn al-Qūṭiyya, «كتاب الأفعال» (shamela.ws/book/16406, pp. 103, 113, 278, 284);
Ibn Hishām, «مغني اللبيب» (shamela.ws/book/6972, pp. 127, 175, 388); al-Murādī, «الجنى الداني في حروف المعاني» (shamela.ws/book/26099,
pp. 3, 14, 171, 339, 395, 396). The e-texts' own vowels only — nothing added. Every `ar` of a book line in the two JSON files is cut from
this file by script and proved a substring of it by the smoke check «v365 — …». Public domain (the owner's list, 2026-11-30).

### v365-S2 — al-Mubarrad's «الكامل» and Ibn ʿAbd Rabbih's «العقد الفريد» (page ranges read) and the three stories cut from them (tag `stories365b`)

- `al-kamil-al-mubarrad-src.txt` — Abū al-ʿAbbās Muḥammad ibn Yazīd al-Mubarrad (d. 285 AH), «الكامل في اللغة والأدب», تحقيق محمد أبو الفضل إبراهيم، دار الفكر العربي، القاهرة، ط ٣، ١٤١٧ هـ / ١٩٩٧ م
  (Shamela book 8505, «ترقيم الكتاب موافق للمطبوع»). Only the Shamela pages read: 6–9 (= vol. 1, printed pp. 10–13). House format
  `=== p. <shamela page> (<vol>:<printed page>) [<heading>] ===`, matn, then «--- hashiya ---»; Shamela's letters and scattered marks unchanged.
- `al-iqd-al-farid-src.txt` — Ibn ʿAbd Rabbih al-Andalusī (d. 328 AH), «العقد الفريد», دار الكتب العلمية، بيروت، ط ١، ١٤٠٤ هـ (Shamela book 23789). The S2 wave
  read Shamela pp. 230–231 (vol. 1, pp. 227–228) and 1163 (vol. 4, p. 67); the file name is shared with v365-S1, whose page ranges the orchestrator unions in
  (pages are merged, never dropped).
- Both are built by `tools/authoring/stories365b_src.py <iqd|kamil> <pages>` (run with `python3 -I`; the cache is the downloaded Shamela html).
- The passages: `iqd-al-arabi-wa-al-amir-src.txt` (L4), `iqd-ismun-mushtaqqun-min-ismik-src.txt` (L5), `kamil-abu-bakr-fi-illatihi-src.txt` (L6) — each written
  by its author script from the book file (spans joined by «…»).

### v365-S1 — Raʾfat al-Bāshā's «صور من حياة الصحابة» (`suwar-min-hayat-al-sahaba-src.txt`)

- `suwar-min-hayat-al-sahaba-src.txt` — ʿAbd al-Raḥmān Raʾfat al-Bāshā (d. 1406 AH / 1986), «صور من حياة الصحابة», the publisher's new two-volume
  edition (Shamela book 30089, https://shamela.ws/book/30089), Shamela pp. 1–700 (vol. 1 and the start of vol. 2), built by `tools/authoring/suwar_src.py`
  (run with `python3 -I`; re-runnable) from the cached pages. House format `=== p. <shamela page> (<vol>:<printed page>) [<companion's chapter>] ===`, matn,
  then «--- hashiya ---» (the book's word glosses — never authored). The e-text is FULLY VOWELLED and kept exactly as given, footnote markers «(١)» and the
  ligature ﷺ included. The owner, 2026-11-30, in his words: «Copyright is not problem he has bestowed the rights to the ummah.» (Note: the publisher's
  word on Shamela pp. 1–2 asserts its sole right to print and distribute the author's books — recorded here so the owner's statement can be weighed against it.)
- Packages from it (each `tools/authoring/author_<slug>.py`, proved letter-for-letter and vowel-for-vowel against this file by the «v365-S1» smoke check):
  `suwar-ma-bika-ya-umayr` (ʿUmayr ibn Saʿd, printed pp. 243–244), `suwar-amirukum-faqir` (Saʿīd ibn ʿĀmir, printed pp. 25–26),
  `suwar-bal-uqimu-maak` (Zayd ibn Ḥāritha chooses, printed pp. 213–214).

### v365-N — al-Murādī's «الجنى الداني في حروف المعاني» (`al-jana-al-dani-src.txt`)

- `al-jana-al-dani-src.txt` — al-Ḥasan b. Qāsim al-Murādī, Ibn Umm Qāsim (d. 749 AH), «الجنى الداني في حروف المعاني» (Shamela book 26099),
  https://shamela.ws/book/26099/1 to /604 — whole (printed pp. 19–622 of the Shamela edition): the muqaddima (five faṣls) and five bābs
  by the number of letters (الأحادي p. 12, الثنائي p. 167, الثلاثي p. 341, الرباعي p. 490, الخماسي p. 597 — Shamela pages). The owner
  (2026-11-30): «This is also a nahw feeder and teacher». Built by `tools/authoring/jana_src.py` (a wrapper of `shamela_src.py`; house
  format `=== p. <shamela page> (<printed page>) [<Shamela's section>] ===`). The e-text is UNVOWELLED (Qurʾān included): every vowel
  the app shows on its words is ours. The e-text drops some ḥarf headings (the bāʾ, p. 18, sits under «[الهمزة]» in Shamela's table);
  the map `content/rules/toc_jana.json` (v365-N) places each ḥarf by the book's own first line. Never corrected.

### v368-Q — Ibn Hishām's «شرح قطر الندى وبل الصدى» (`sharh-qatr-al-nada-src.txt`)

- `sharh-qatr-al-nada-src.txt` — Jamāl al-Dīn Ibn Hishām al-Anṣārī (d. 761 AH), «شرح قطر الندى وبل الصدى» (Shamela book 6970),
  https://shamela.ws/book/6970/1 to /309 — whole (printed pp. 10–334 of the Shamela edition; 86 sections of Shamela's table, no
  footnotes). Given by the owner's brief of 2026-12-02 as a naḥw feeder and teacher. Built by `tools/authoring/qatr_src.py`
  (`shamela_src.py`'s reading of a page; house header `=== p. <shamela page> (<printed page>) [<Shamela's section>] ===`). The matn
  (Qaṭr al-Nadā) and the sharḥ are told apart by the e-text's OWN marks — a standalone «ص» opens the matn, a standalone «ش» the
  sharḥ (272 marks, alternating); the converter only breaks a paragraph at them and adds OUR marker lines `--- matn ---` /
  `--- sharh ---` / `--- heading ---` (a section title of the editor's). Two marks the e-text drops are supplied as marker lines
  only (p. 97: the matn «وظرفا منصوبا نحو …» has no «ص»; p. 137: the sharḥ opens the page with no «ش»). The e-text's vowels are
  MECHANICAL (no case endings, slips such as «أسم», «الأساء»): the LETTERS are the witness (`tools/ledger/qatr_common.py` `key()`
  folds harakāt, the alif forms, ى / ة); it has no punctuation and no verse layout. Never corrected.

### v368-M — Ibn Hishām's «مغني اللبيب عن كتب الأعاريب» (`mughni-al-labib-src.txt`)

- `mughni-al-labib-src.txt` — Jamāl al-Dīn ʿAbd Allāh b. Yūsuf Ibn Hishām al-Anṣārī (d. 761 AH), «مغني اللبيب عن كتب الأعاريب»
  (Shamela book 6972), https://shamela.ws/book/6972/1 to /906 — whole: the muqaddima and the eight bābs (Shamela pages: Bāb 1 the
  mufradāt 6–477, Bāb 2 the sentences 478–553, Bāb 3 the ẓarf and the jārr 554–575, Bāb 4 576–671, Bāb 5 672–841, Bāb 6 842–859,
  Bāb 7 860–871, Bāb 8 872–906). Printed page = Shamela page + 11 to p. 196, + 12 from p. 197 (the page divs' own numbers; p. 5's
  «1316» is the e-text's slip). Built by `tools/authoring/mughni_src.py` (a wrapper of `shamela_src.py`; house format
  `=== p. <shamela page> (<printed page>) [<Shamela's section>] ===`). The e-text carries MECHANICAL vowels and NO punctuation; āyāt
  stand in `{…}` (a few in `(…)`), verses in `(… ... …)` after the e-text's own shāhid counter (sometimes cut: «٣١ -» for 311). Its
  LETTERS are the witness; the vowels are shown as the e-text has them and declared so. The e-text drops some entry headings (آ, أيا,
  أجل run inside one line; «يا» has none) — the map `content/rules/toc_mughni.json` (v368-M) places each entry by the book's own
  first words. Never corrected.

### v371-S — Baḥraq's «فتح الأقفال وحل الإشكال بشرح لامية الأفعال» (`lamiyyat-al-afal-bahraq-src.txt`)

- `lamiyyat-al-afal-bahraq-src.txt` — Jamāl al-Dīn Muḥammad b. ʿUmar Baḥraq al-Yamanī (869–930 AH), «فتح الأقفال وحل الإشكال بشرح لامية
  الأفعال», known as al-Sharḥ al-Kabīr, on Ibn Mālik's Lāmiyyat al-Afʿāl (the ṣarf of the verb in a qaṣīda rhyming in ـلا); ed. Muṣṭafā al-Naḥḥās,
  Kuwait University, Faculty of Arts, 1414 / 1993. Shamela book 133416 (the owner's link, 2026-12-10), https://shamela.ws/book/133416/1 to /199 —
  whole: the author's muqaddima and the matn's five bābs (the bare verb and its muḍāriʿ; the augmented verb; the participles; the maṣādir; the
  مَفْعَل / مَفْعِل with the noun of the tool), printed pp. 23–221 («ترقيم الكتاب موافق للمطبوع» — the page divs' own numbers = printed). Fetched one
  page at a time with pauses; built by `tools/authoring/lamiyya_src.py` (a wrapper of `shamela_src.py`; house format `=== p. <shamela page> (<printed
  page>) [<Shamela's section>] ===`, matn then «--- hashiya ---» and the editor's notes). The e-text is mostly UNVOWELLED; the matn stands in
  «( … ... … )» — a whole bayt, or a hemistich with the other half dotted out where the commentary takes the verse in pieces; some hemistichs stand
  without parentheses. The commentator quotes his own lines too («وقد نظمت ذلك فقلت»). Never corrected. Ledger: `content/rules/coverage_lamiyya.json`
  (v371-S). Rights of the Shamela edition: to be checked by the owner.

### v371-I — 29 story spans imported verbatim from the Ṭabaqāt and the Siyar (2026-12-10; not yet analysed)

- The owner (2026-12-10): «You have Tabaqat of Ibn al-Sa'd and Zahabi you can feed stories and engines from there also». 17 `tabaqat-<slug>-src.txt`
  (each ONE khabar whole with its isnād, cut from `tabaqat-ibn-sad-src.txt`, matn only, unvowelled as the e-text is) and 12 `siyar-<slug>-src.txt`
  (each ONE contiguous run of lines of «سير أعلام النبلاء» ط الرسالة, Shamela 10906, entries Abū Ḥanīfa 6:397–403 and Ibn al-Mubārak 8:382–420, kept as
  printed with the edition's partial vowelling and footnote marks; the footnotes not copied), each with a `-witness.txt` (the same span in «ط الحديث»,
  Shamela 22669). No line is shared with the earlier tabaqat-/siyar- files. Written by `tools/authoring/story_imports_v371.py`; the list, levels
  proposed, people, Qurʾān / ḥadīth and rights notes are in `research/story-imports-2026-12-10.json` and `.md`. No package exists yet for any of them.

### v371-F — al-Jāmī's «الفوائد الضيائية شرح كافية ابن الحاجب» (`fawaid-diyaiyya-jami-src.txt`)

- `fawaid-diyaiyya-jami-src.txt` — Nūr al-Dīn ʿAbd al-Raḥmān al-Jāmī (Molla Câmî, d. 898 AH), «الفوائد الضيائية» (Şerh-i Molla Câmî), his
  commentary on Ibn al-Ḥājib's Kāfiya; ed. Usāma Ṭāhā al-Rifāʿī (دراسة وتحقيق), two volumes. Shamela book 11370 («الشاملة الذهبية»), from the
  owner's EPUB of shamela.org (`c46eab84ad8645b3be7355aca1c1c729.epub`, 909 KB, dated 2022-04-05; its metadata declares Creative Commons
  BY-NC-SA 3.0 — the edition's own rights to be checked by the owner). Whole: 851 e-text pages (vol. 1: 440, printed 1–451; vol. 2: 411, printed 2–412 —
  the e-text skips some printed numbers); the editor's study comes first, the edited text from 1:163. Built by `tools/authoring/fawaid_src.py` (the EPUB unpacked into its own folder, read with `python -I`; house format
  `=== p. <n> (<vol>:<page>) [] ===`, the e-text's own page marks «[v/ p]»). The text is MAMZŪJ: the matn of the Kāfiya stands between “ … ”, but
  the quotes are not reliable (a gloss sometimes inside, a matn word outside); the manuscript's folio marks («/١٤٦/أ/») stay where the e-text has
  them; the editor's notes follow the page. Mostly unvowelled. Never corrected. Ledger: `content/rules/coverage_fawaid.json` (v371-F).


### v371-H — 25 story spans imported verbatim from al-Kāndhlawī's «حياة الصحابة» (2026-12-10; not yet analysed)

- The owner (2026-12-10): «Hayat al-Sahaba also kind of good resource». Muḥammad Yūsuf al-Kāndhlawī (1335–1384 AH / 1917–1965), «حياة الصحابة»;
  the edition as Shamela names it: ed. Bashshār ʿAwwād Maʿrūf («حققه، وضبط نصه، وعلق عليه»), Muʾassasat al-Risāla, Beirut, 1st ed. 1420/1999,
  5 vols, «ترقيم الكتاب موافق للمطبوع». Shamela book 8528, https://shamela.ws/book/8528/1 to /1779 (printed 1:33 to 4:205 — the e-text stops
  inside bāb 12 and has no footnotes), fetched 2026-12-10 one page at a time with pauses; the cache stays in the scratchpad, the whole book is
  NOT copied into the shelf. 25 `hayat-<slug>-src.txt` — each ONE contiguous run of whole paragraphs (a narration with the compiler's own
  source line «أخرج …» / «كذا في …»), copied as the e-text gives it (partial vowelling, inline verse references); `hayat-al-sahaba-toc.json` —
  765 headings of Shamela's menu and the 12 bābs of the text, with Shamela page and vol:page. Written by `tools/authoring/story_imports_hayat_v371.py`
  (spec: `story_imports_hayat_v371.json`); list, levels proposed, people, Qurʾān / ḥadīth, the classical source each narration names, overlaps
  and the rights note in `research/story-imports-hayat-2026-12-10.json` and `.md`. Rights of the edition: to be decided by the owner. No package
  exists yet for any of them.

### v372-DATA — the classical iʿrāb books (2026-12-21; sources of the classical iʿrāb corpora, not shelf content)

- The owner (2026-12-21): «Take more sentences from classical books — Mushkil al-Iʿrāb, Iʿrāb al-Qurʾān, Iʿrāb Thalāthīn Sūra … or the detailed
  iʿrāb analysis in the sharḥs and ḥāshiyas …; create more training and test data.» Nine files, written by `tools/eval/iarab372_src.py` from
  Shamela pages fetched 2026-12-21 one at a time with pauses (the cache stays in the scratchpad), the house format
  `=== p. <Shamela page> (<printed page>) ===`. **The author's text only:** the editors' footnotes are cut (everything under the page's rule),
  footnote calls dropped; what an editor set in square brackets stays in its brackets; never corrected. Authors d. 338–911 AH — public domain;
  the editions (their notes, headings, brackets and vowelling) are the editors'. The Shamela numbers and editions are the ones the owner's own
  list of 300 iʿrāb passages links to (`research/owner-sentences/irab-300-2026-12-21.csv`) wherever the book is in his list.
- Qurʾān: `iarab-thalathin-sura-ibn-khalawayh-src.txt` — Ibn Khālawayh (d. 370), «إعراب ثلاثين سورة من القرآن الكريم», Dār al-Kutub al-Miṣriyya
  1360 / 1941, Shamela 13237, /1–/242 whole · `mushkil-iarab-al-quran-makki-src.txt` — Makkī b. Abī Ṭālib (d. 437), «مشكل إعراب القرآن», ed. Ḥātim
  Ṣāliḥ al-Ḍāmin, Muʾassasat al-Risāla, 2nd ed. 1405, Shamela 5538, /1–/795 whole · `al-tibyan-fi-iarab-al-quran-ukbari-src.txt` — Abū al-Baqāʾ
  al-ʿUkbarī (d. 616), «التبيان في إعراب القرآن», ed. ʿAlī Muḥammad al-Bijāwī, ʿĪsā al-Bābī al-Ḥalabī, Shamela 22928, /1–/1313 whole (fully
  vowelled e-text) · `iarab-al-quran-nahhas-src.txt` — Abū Jaʿfar al-Naḥḥās (d. 338), «إعراب القرآن», notes by ʿAbd al-Munʿim Khalīl Ibrāhīm, Dār
  al-Kutub al-ʿIlmiyya, 1st ed. 1421, Shamela 23587, /1–/1417 whole (the editor's verse locators «[[سورة … : آية …]]» stand in the text) ·
  `al-durr-al-masun-samin-pilot-src.txt` — al-Samīn al-Ḥalabī (d. 756), «الدر المصون», ed. Aḥmad Muḥammad al-Kharrāṭ, Dār al-Qalam, Shamela
  9057, /2–/71 only (the Fātiḥa: the pilot).
- Ḥadīth, written UNIT BY UNIT (one ḥadīth with what the author says of it; header `=== <unit id> — p. … — <tier> ===`), **every unit of the
  LOCKED draw left out** (its place is marked): nobody who mines these files for rules reads the answers of the locked ḥadīth test
  (`content/eval/locked_hadith372.jsonl`, CLAUDE.md «v372-DATA»). `iarab-ma-yushkil-min-alfaz-al-hadith-ukbari-src.txt` — al-ʿUkbarī (d. 616),
  «إعراب ما يشكل من ألفاظ الحديث النبوي», ed. ʿAbd al-Ḥamīd Hindāwī, Muʾassasat al-Mukhtār, Cairo 1420 / 1999, Shamela 7001 (350 of 419 units) ·
  `uqud-al-zabarjad-suyuti-src.txt` — al-Suyūṭī (d. 911), «عقود الزبرجد على مسند الإمام أحمد», ed. Salmān al-Quḍāh, Dār al-Jīl 1414 / 1994, Shamela
  14299 (1,057 of 1,279) · `shawahid-al-tawdih-ibn-malik-src.txt` — Ibn Mālik (d. 672), «شواهد التوضيح والتصحيح لمشكلات الجامع الصحيح», ed. Ṭāhā
  Muḥsin, Maktabat Ibn Taymiyya 1405, Shamela 98123 (58 of 67) · `al-udda-fi-iarab-al-umda-ibn-farhun-src.txt` — Badr al-Dīn Ibn Farḥūn (d. 769),
  «العدة في إعراب العمدة», Maktab al-Hady li-Taḥqīq al-Turāth, Dār al-Imām al-Bukhārī, Doha, Shamela 150600 (325 of 417 ḥadīths of ʿUmdat
  al-Aḥkām; each with its matn as the edition prints it, vowelled).
- The retired sūras (`roles_split.json` → `vowel_locked`) are the Qurʾān part of the locked VOWELLING set: the Tibyān's vowelled quotations of
  their verses are in its file as in the book — reading matter, not material for the vowelling engine, a prior or a model.

### v373-SRC — the prints fetched to prove the stories that had no source text here (2026-12-22)

Each built by `tools/authoring/shamela_src_v373.py` (`python3 -I`, the cached pages as argument; the house page format of `sira_src.py`:
`=== p. <shamela page> (<printed page>) [<section>] ===`, the editor's notes under `--- hashiya ---`). They are WITNESSES: nothing in a
package was changed by them; `tools/authoring/sources_proof_v373.py` proves every received story against its source(s) sentence by sentence and
lists every divergence for the owner (`research/story-sources-proof-2026-12-22.json`, summary in `research/story-sources-2026-12-22.md`).
- `al-kafiya-matn-shamela-src.txt` — Ibn al-Ḥājib (d. 646), «الكافية في علم النحو» (with «الشافية»), ed. Ṣāliḥ ʿAbd al-ʿAẓīm al-Shāʿir, Maktabat
  al-Ādāb, Cairo, 1st ed. 2010 (Shamela book 122234), https://shamela.ws/book/122234/1 to /55 — whole. For `al-kafiya` (its matn was taken from
  the Ottoman notebook `kafiya-ibn-hajib-sual-cevap.txt`, where the notebook quotes it, and «restored» elsewhere).
- `shudhur-al-dhahab-matn-shamela-src.txt` — Ibn Hishām (d. 761), «متن شذور الذهب», Muṣṭafā al-Bābī al-Ḥalabī, «الطبعة الأخيرة», vowelled
  (Shamela book 96770, prepared by Abū Yāsir al-Jazāʾirī), /1 to /34 — whole. A second witness for `shudhur-al-dhahab` (read from the owner's
  page images of the sharḥ).
- `khulasat-al-afkar-mukhtasar-al-manar-src.txt` — Ibn Quṭlūbughā (d. 879), «خلاصة الأفكار شرح مختصر المنار», ed. Ḥāfiẓ Thanāʾ Allāh al-Zāhidī,
  Dār Ibn Ḥazm, 1st ed. 1424/2003 (Shamela book 124365), /1 to /140 — whole; the matn of his «مختصر المنار», which Shamela sets in marked spans,
  is listed per page under `--- matn (marked) ---`. For `mukhtasar-al-manar`.
- `mukhtasar-al-quduri-src.txt` — al-Qudūrī (d. 428), «مختصر القدوري في الفقه الحنفي», ed. Kāmil Muḥammad Muḥammad ʿUwayḍa, Dār al-Kutub al-ʿIlmiyya,
  1st ed. 1418/1997 (Shamela book 124336), /1 to /239 — whole. For `kitab-al-buyu` and `kitab-al-kaffarat` (whose attributions name al-Qudūrī).
- `ashbah-ibn-nujaym-wasiyya-abi-yusuf-src.txt` — Ibn Nujaym (d. 970), «الأشباه والنظائر على مذهب أبي حنيفة النعمان», notes by Zakariyyā ʿUmayrāt,
  Dār al-Kutub al-ʿIlmiyya, 1st ed. 1419/1999 (Shamela book 1666), /346 to /361 only — the pages that carry Abū Ḥanīfa's testament to Abū
  Yūsuf. For `wasiyyat-abi-yusuf-L5` («the genuine classical wording … to be checked against a critical printed edition»).
- `bughyat-al-idah-talkhis-src.txt` — ʿAbd al-Mutaʿāl al-Ṣaʿīdī (d. 1391), «بغية الإيضاح لتلخيص المفتاح في علوم البلاغة» (al-Qazwīnī's Talkhīṣ
  set out with his own al-Īḍāḥ), Maktabat al-Ādāb, 17th ed. 1426/2005, 4 vols (Shamela book 10281), /1 to /710 — whole (the last pages are
  indexes). For `talkhis-al-miftah` (read from the Ottoman-Turkish commentary file, its matn «restored» where the file gave only the Ottoman).

### v376-RUL — four grammars fetched to feed the rule extractor (2026-12-23; sources of rules, not shelf content)

Pages from shamela.ws by `tools/authoring/shamela_src.py` (cached, one request at a time), page format `=== p. <shamela page> (<printed page>) [<section>] ===`.
The author's text alone: the editors' introductions, notes, note numbers and indices are left out. The bracketed headings of the prints are the
editors'; the extractor reads them only as the place of a rule, never as a statement. Chosen by what the engines miss on the open sets.
- `al-mufassal-zamakhshari-src.txt` — al-Zamakhsharī (d. 538), «المفصل في صنعة الإعراب», ed. ʿAlī Bū Mulḥim, Maktabat al-Hilāl, Beirut, 1st ed. 1993
  (Shamela book 759), 414 pages. For the kinds of the word (what only a noun, a verb, a particle takes), the largest group of open misses.
- `al-mumti-ibn-usfur-src.txt` — Ibn ʿUṣfūr (d. 669), «الممتع الكبير في التصريف», ed. Fakhr al-Dīn Qabāwa, Maktabat Lubnān, Beirut, 1st ed. 1996
  (Shamela book 8667, pp. 21–471). For the forms: patterns, added letters, iʿlāl, ibdāl, idghām.
- `awdah-al-masalik-src.txt` — Ibn Hishām (d. 761), «أوضح المسالك إلى ألفية ابن مالك», ed. Barakāt Yūsuf Habbūd, Dār al-Fikr,
  Beirut, 1420/2000, 4 vols (Shamela book 11825), 1,120 pages. Shamela has it only to the chapter on the two nūns of emphasis (4:110).
  For the offices: which noun is khabar, ḥāl, naʿt, object.
- `al-ajurrumiyya-src.txt` — Ibn Ājurrūm (d. 723), «المقدمة الآجرومية», Dār al-Ṣumayʿī, 1419/1998 (Shamela book 11371), 30 pages: the whole matn. For the
  plain statement of a basic rule.

### v376-STO — short tales and proverb tales, batch 1 (2026-12-23)

Twelve spans, each ONE whole tale cut from the Shamela page its header names (letters and printed vowels as the e-text gives them, the page-break
mark «⦗n⦘» kept, no editor's note or heading), saved before the package was written by `tools/authoring/author_<slug>.py`; the kit
`tools/authoring/stories376_common.py` refuses a package whose words are not the span's.
- from Ibn al-Jawzī (d. 597), «الأذكياء» (Shamela 6938): `adhkiya-al-hidaa-wa-al-samaka-src.txt`, `adhkiya-al-asad-al-marid-src.txt`,
  `adhkiya-ibn-al-zubayr-wa-umar-src.txt`, `adhkiya-sulayman-wa-al-iwazz-src.txt`, `adhkiya-al-fath-wa-al-mutasim-src.txt`,
  `adhkiya-abu-hanifa-wa-al-maa-src.txt`.
- from al-Maydānī (d. 518), «مجمع الأمثال» (12929): `mathal-mawaid-urqub-src.txt`, `mathal-ahmaq-min-habannaqa-src.txt`,
  `mathal-fi-baytihi-yuta-al-hakam-src.txt`, `mathal-atma-min-ashab-src.txt`; from Abū ʿUbayd (d. 224), «الأمثال» (135):
  `mathal-yadaka-awkata-src.txt`; from al-Bakrī (d. 487), «فصل المقال» (1025): `mathal-ajall-min-al-harsh-src.txt`.
- the witnesses of the four corrections: `mathal-mawaid-urqub-witness.txt`, `mathal-fi-baytihi-yuta-al-hakam-witness.txt`,
  `mathal-atma-min-ashab-witness.txt` (al-Mufaḍḍal ibn Salama's «الفاخر», 9236, and the books their headers name).
- batch 2 (2026-12-23), twelve more spans in the same form: from «الأذكياء» (6938) `adhkiya-al-sabi-wa-al-taam-src.txt`, `adhkiya-al-asmai-wa-al-ghulam-src.txt`,
  `adhkiya-al-dabu-wa-al-zabya-src.txt`; from Ibn al-Jawzī's «أخبار الحمقى والمغفلين» (11068, Dār al-Fikr al-Lubnānī 1410/1990; the page headings are the
  editor's and are not taken) `hamqa-al-sabi-ala-atiqihi-src.txt`, `hamqa-al-ijl-wa-al-jubb-src.txt`, `hamqa-al-shaykh-wa-al-nahw-src.txt`,
  `hamqa-abu-yusuf-wa-al-samit-src.txt`; from Abū Hilāl al-ʿAskarī (d. c. 395), «جمهرة الأمثال» (6897; Shamela gives the volume, not the printed page)
  `mathal-kull-al-sayd-src.txt`, `mathal-aba-al-haqin-src.txt`, `mathal-duna-dha-src.txt`, `mathal-gharthan-src.txt`, `mathal-sadaqani-sinn-bakrih-src.txt`.

### v376-FQH — short Ḥanafī passages for the shelf «الْفِقْه» (2026-12-23)

One file per package, named `<slug>-src.txt`: the exact passage, copied letter for letter from the e-text (no page heading, no editor's note), with its
Shamela and printed page. A misprint corrected in a package is named here and in the about note, never changed in the source file. Built from the cached
Shamela pages, one request at a time. The survey behind the choice is `research/fiqh-sources-2026-12-23.md`.
- `kitab-al-luqata-src.txt`, `kitab-al-mawat-src.txt`, `kitab-al-sawm-al-hilal-src.txt`, `kitab-al-qada-src.txt` — al-Qudūrī (d. 428), «المختصر», ed. ʿUwayḍa,
  DKI 1418/1997 (Shamela book 124336), printed pp. 135–136, 140, 62, 225. Witnesses, read beside every word: al-Ḥaddādī (d. 800), «الجوهرة النيرة», 1322
  (Shamela book 21596, its matn vowelled) and al-Maydānī (d. 1298), «اللباب» (Shamela book 21496).
- `fiqh-al-khawkha-src.txt`, `fiqh-sittumiat-dinar-src.txt`, `fiqh-al-mal-al-madfun-src.txt` — al-Ṣaymarī (d. 436), «أخبار أبي حنيفة وأصحابه», ʿĀlam al-Kutub,
  2nd ed. 1405/1985 (Shamela book 6651), printed pp. 31, 34, 39.
- Stage two, the worship chapters: `kitab-al-wudu-src.txt`, `kitab-al-tayammum-src.txt`, `kitab-al-salat-al-mawaqit-src.txt`, `kitab-al-salat-al-shurut-src.txt`,
  `kitab-al-zakat-src.txt`, `kitab-al-sawm-al-udhr-src.txt` — al-Qudūrī, the same print, pp. 11, 15–16, 23–24, 26–27, 51 and 56, 63–64; each file names its misprints
  and the pages of al-Jawhara (vol. 1) they were corrected on.
- Stage three, the authority texts with their reasons: `fiqh-hidaya-niyyat-al-wudu-src.txt`, `fiqh-hidaya-waqt-al-zuhr-src.txt`, `fiqh-hidaya-khata-al-zakat-src.txt`,
  `fiqh-hidaya-al-luqata-src.txt`, `fiqh-hidaya-al-wadia-src.txt`, `fiqh-hidaya-al-ariya-src.txt` — al-Marghīnānī (d. 593), «الهداية في شرح بداية المبتدي», corr. Ṭalāl Yūsuf,
  Dār Iḥyāʾ al-Turāth al-ʿArabī 1425/2004 (Shamela book 11820), 1:16, 1:40, 1:112, 2:417, 3:213, 3:220; unvowelled, read word by word beside the vowelled text in al-Bābartī (d. 786),
  «العناية» (Shamela book 9403). `fiqh-mukhtar-al-sulh-src.txt`, `fiqh-mukhtar-al-waqf-src.txt` — al-Mawṣilī (d. 683), «الاختيار لتعليل المختار», al-Ḥalabī 1356/1937
  (Shamela book 1066), 3:5 and 3:40–41; vowelled. Ḥadīth places: al-Zaylaʿī, «نصب الراية» (11428); Ibn Ḥajar, «الدراية» (5908); Ibn Quṭlūbughā, «التعريف والإخبار» (30086).
- Stage four, five passages of the matn itself: `fiqh-mukhtar-al-tarawih-src.txt` (1:68–70), `fiqh-mukhtar-al-sawm-src.txt` (1:125–127), `fiqh-mukhtar-al-akl-src.txt` (4:172–174),
  `fiqh-mukhtar-al-adhan-src.txt` (1:42–44), `fiqh-mukhtar-al-miyah-src.txt` (1:13–16) — al-Mawṣilī (d. 683), «المختار للفتوى», the matn at the head of each page of «الاختيار» (Shamela book 1066);
  vowelled. The author's signs of difference (ف ز س م) are kept in the source file and stand outside the sentence in the package.
- Stage five, three contracts of trust in the same matn: `fiqh-mukhtar-al-luqata-src.txt` (3:32–35, whole), `fiqh-mukhtar-al-ariya-src.txt` (3:56–57, its middle), `fiqh-mukhtar-al-wadia-src.txt` (3:25–28, whole).
- Witnesses for a vowel or a reading, read from the Shamela dump and named in the about notes (book:page): al-Jawhara (21596), al-ʿInāya (9403), Fatḥ al-qadīr (21744), Tabyīn al-ḥaqāʾiq (23023),
  Badāʾiʿ al-ṣanāʾiʿ (8183), al-Baḥr al-rāʾiq (12227), Majmaʿ al-anhur (21644), al-Hindiyya (21640), Radd al-muḥtār (21613), al-Mabsūṭ (5423), al-Lubāb (21496), Ibn Quṭlūbughā's al-Taṣḥīḥ (985, DKI 2003).
- `fiqh-la-arju-al-janna-src.txt` — Ibn Nujaym (d. 970), «الأشباه والنظائر», DKI 1419/1999 (Shamela book 1666), printed p. 366.
- stage two (2026-12-23), the beginners' retellings `kalila-01…10` and `sahl-*` carry NO source text here: their words are ours, and each package's
  note names the book and page it retells (26537 «كليلة ودمنة», 6938 «الأذكياء», 11068 «أخبار الحمقى», 12929 «مجمع الأمثال») and says what was changed.
  The few phrases kept from the book are listed under `kept` in `research/retellings377.json`; the plan is `research/beginner-shelf-plan-2026-12-23.md`.
- the second serial `rihla-01…10` (2026-12-23) carries no source text either: Ibn Baṭṭūṭa (d. 779), «تحفة النظار في غرائب الأمصار وعجائب الأسفار» (Shamela book 12009), retold; volume and page
  stand in each package's note, the few words kept under `kept` in `research/retellings377.json`. The editor's notes, headings and vowels were not used.
- night 380 (2026-12-23), nine received spans on the shelf «akhbar», each saved before the package was written, with its Shamela page (list: `research/stories380.json`):
  - al-Tanūkhī (d. 384), «الفرج بعد الشدة», ed. ʿAbbūd al-Shāljī, Dār Ṣādir 1398/1978 (Shamela book 12828): `faraj-al-arabiyya-wa-al-barad-src.txt` 1:181, `faraj-al-kis-wa-al-sariya-src.txt` 3:93;
    the same, «نشوار المحاضرة» (10275): `faraj-al-qurud-wa-al-qalanis-src.txt` 2:347.
  - Ibn Qutayba (d. 276), «عيون الأخبار», DKI 1418 (23790): `uyun-umar-wa-al-hulla-src.txt` 1:118; Ibn ʿAbd Rabbih (d. 328), «العقد الفريد», DKI 1404 (23789): `uyun-al-mansur-wa-azhar-src.txt` 1:216;
    al-Ibshīhī (d. 850 or 852), «المستطرف», ʿĀlam al-Kutub 1419 (23802): `uyun-ibn-jafar-wa-al-ghulam-src.txt` p. 170. The passages that carry the three corrected letters, or a like wording: the three `uyun-*-witness.txt`.
  - al-Khaṭīb al-Baghdādī (d. 463), «الرحلة في طلب الحديث», ed. Nūr al-Dīn ʿItr 1395/1975 (13020): `ilm-hushaym-wa-ibn-asim-src.txt` no. 73, pp. 173–175; Ibn ʿAbd al-Barr (d. 463), «جامع بيان العلم وفضله», 1414/1994
    (22367): `ilm-ibn-abbas-ala-al-bab-src.txt` no. 507, 1:365–366; al-Damīrī (d. 808), «حياة الحيوان الكبرى», DKI 1424 (10664): `ilm-al-qubbara-wa-al-khisal-src.txt` 2:327. Their witnesses are named in the packages' notes.
- v491 (2026-12-24), eight received tales about grammar on the shelf «akhbar», each saved before the package was written, with its Shamela page (list: `research/stories491.json`):
  - Ibn al-Jawzī (d. 597), «الأذكياء» (6938): `adhkiya-al-asmai-wa-al-qirba-src.txt` p. 197; the same, «أخبار الحمقى والمغفلين», 1410/1990 (11068): `hamqa-al-qassab-wa-al-nahwi-src.txt` p. 122,
    `hamqa-abu-alqama-wa-al-tabib-src.txt` p. 123.
  - Ibn ʿAbd Rabbih (d. 328), «العقد الفريد», DKI 1404 (23789): `iqd-al-shabi-wa-al-hajjaj-src.txt` 2:6, `iqd-shurayh-wa-al-mirath-src.txt` 2:310, `iqd-abu-bakr-wa-bai-al-thawb-src.txt` 2:322.
  - Ibn Qutayba (d. 276), «عيون الأخبار», DKI 1418 (23790): `uyun-al-arabi-fi-al-suq-src.txt` and `uyun-ziyad-wa-al-mirath-src.txt`, both 2:174.
- v491, the prayer of the sick: `kitab-al-salat-al-marid-src.txt` — al-Qudūrī (d. 428), «المختصر», DKI 1418/1997 (124336), printed p. 36; its two misprints were read on al-Jawhara (21596) 1:80 and al-Lubāb (21496) 1:100.
- v494 (2026-12-25), six received reports on how scholars sought knowledge (shelf «akhbar», ids `sabr-*`; list: `research/stories494saf.json`), after the subject of ʿAbd al-Fattāḥ Abū Ghudda's
  «صفحات من صبر العلماء» (2nd ed., Aleppo 1394/1974). His book is only the guide to the places (its part and report number stand in each file); none of his own prose is here. The letters are the first sources':
  - al-Dhahabī (d. 748), «سير أعلام النبلاء», Muʾassasat al-Risāla 1405 (10906): `sabr-al-samaka-src.txt` 13:266, `sabr-ibn-tahir-wa-al-dirham-src.txt` 19:367.
  - al-Khaṭīb al-Baghdādī (d. 463), «تاريخ بغداد», ed. Bashshār ʿAwwād Maʿrūf 1422 (736): `sabr-al-bukhari-wa-al-siraj-src.txt` 2:332; al-Bukhārī (d. 256), «الأدب المفرد», Maktabat al-Maʿārif 1419 (9647):
    `sabr-jabir-wa-al-bair-src.txt` no. 970, pp. 539–540, sound (al-Albānī) — the package stops before the ḥadīth itself.
  - Abū Bakr al-Mālikī (d. after 453), «رياض النفوس», Dār al-Gharb al-Islāmī 1414 (148883): `sabr-asad-wa-al-maa-src.txt` 1:258; al-Subkī (d. 771), «طبقات الشافعية الكبرى», Hajar 1413 (6739):
    `sabr-al-ghazali-wa-al-lusus-src.txt` 6:195.
  The five easy retellings (`sabr-*-sahl`) carry no source text of their own.

- v494 (2026-12-25), six reports of the Prophet ﷺ as a teacher, for the shelf «Öğreten Peygamber» (list: `research/stories494-mua.json`). The subject is that of ʿAbd al-Fattāḥ Abū Ghudda's «الرسول المعلم ﷺ وأساليبه في التعليم»; the letters are the ḥadīth books' own, not his:
  - al-Bukhārī (d. 256), «الصحيح», the Sulṭāniyya, Bulaq 1311 (1681): `hadith-muallim-ma-adadta-laha-src.txt` no. 6171, 8:40; `hadith-muallim-al-nakhla-src.txt` no. 131, 1:38; `hadith-muallim-al-khatt-al-murabba-src.txt` no. 6417, 8:89.
  - Muslim (d. 261), «الصحيح», ed. ʿAbd al-Bāqī (1727): `hadith-muallim-abu-rifaa-wa-al-kursi-src.txt` no. 876, 2:597; `hadith-muallim-muawiya-al-sulami-src.txt` no. 537, 1:381–382 (its first part).
  - Abū Dāwūd (d. 275), «السنن», ed. al-Arnaʾūṭ, Dār al-Risāla al-ʿĀlamiyya (117359): `hadith-muallim-abu-umayr-src.txt` no. 4969, 7:325 (sound; its core in al-Bukhārī 6203 and Muslim 2150).

- v494 (2026-12-25), «The worth of time»: six reports that ʿAbd al-Fattāḥ Abū Ghudda (d. 1417) gathers in «قيمة الزمن عند العلماء», each taken from its FIRST source, never from his book, and saved before the package was written, with its Shamela page (list: `research/stories494-zem.json`):
  - al-Dhahabī (d. 748), «سير أعلام النبلاء», al-Risāla (3974): `zaman-qalam-bi-dinar-src.txt` 10:629.
  - al-Khaṭīb (d. 463), «الجامع لأخلاق الراوي», ed. al-Ṭaḥḥān (4770): `zaman-ubayd-wa-ukhtuhu-src.txt` 2:178, no. 1542.
  - Ibn ʿAsākir (d. 571), «تبيين كذب المفتري» (2286): `zaman-sulaym-wa-al-qalam-src.txt` p. 263.
  - al-Tirmidhī (d. 279), «الشمائل المحمدية», Mecca 1413 (4793): `zaman-nass-amlihi-alayya-src.txt` p. 70, the report after no. 60; the ḥadīth itself is not copied.
  - Ibn al-Jawzī (d. 597), «صيد الخاطر», Dār al-Qalam 1425 (4435): `zaman-nass-ibn-al-jawzi-src.txt` p. 13, with the differing wording of p. 241 named.
  - al-Nawawī (d. 676), «بستان العارفين», Dār al-Rayyān (4620): `zaman-nass-al-siraj-src.txt` pp. 79–80.

- v495 (2026-12-30), eleven reports of the scholars in four series (İlk ders, Âlimlerin anneleri, Hoca ile talebe, Doğruluk ve emanet), each from the older source and saved before the package was written, with its Shamela page (list: `research/stories495-ula.json`):
  - al-Khaṭīb (d. 463), «تاريخ بغداد», ed. Bashshār (707): `ulama-qalam-ibn-al-mubarak-src.txt` 11:407; `ulama-umm-abi-hanifa-src.txt` 15:501; the second line of `ulama-abu-hanifa-wa-al-muallim-src.txt` 15:457.
  - al-Khaṭīb, «الجامع لأخلاق الراوي», ed. al-Ṭaḥḥān (4770): `ulama-umm-malik-src.txt` 1:384, no. 892; the line on Rabīʿa is from al-Qāḍī ʿIyāḍ, «ترتيب المدارك» 1:130 (7069), quoted in the head of the file.
  - al-Ṣaymarī (d. 436), «أخبار أبي حنيفة وأصحابه» (2328): `ulama-abu-hanifa-wa-al-muallim-src.txt` p. 58; `ulama-abu-hanifa-wa-al-thawb-src.txt` pp. 46, 50–51.
  - al-Dhahabī (d. 748), «سير أعلام النبلاء» (3974): `ulama-umm-sufyan-src.txt` 7:269; `ulama-al-bukhari-wa-al-dakhili-src.txt` 12:393.
  - Ibn Abī Ḥātim (d. 327), «آداب الشافعي ومناقبه» (1328): `ulama-al-shafii-wa-al-jarra-src.txt` p. 20; «الجرح والتعديل», the Taqdima (1615): `ulama-malik-la-uhsin-src.txt` 1:18.
  - Ibn Saʿd (d. 230), «الطبقات الكبير», ed. al-Khānjī (137): `ulama-umm-ibn-sirin-src.txt` 9:197, the first report only.
  - Ṭāshkubrī-zāda (d. 968), «الشقائق النعمانية» (2364): `ulama-al-mufti-wa-al-zanbil-src.txt` p. 174.
  The two easy retellings (`ulama-*-sahl`) carry no source file of their own.
