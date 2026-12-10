"""al-Nadwī, al-Sīra al-Nabawiyya — chapter 125: «زواجه صلى الله عليه وسلم من خديجة» (6), Shamela p. 166, printed p. 174:
«وكان رسول الله صلى الله عليه وسلم مغتبطا بهذا الحلف» to «وألّا يعزّ ظالم مظلوما.» — the Prophet's word on the pact after the
Mission, and what they swore. v371-N."""
from sira_common import *

N_ = 125
TITLE = {"ar": "زَوَاجُهُ صَلَّى اللهُ عَلَيْهِ وَسَلَّمَ مِنْ خَدِيجَةَ (٦)", "en": "His Marriage — Allah Bless Him and Grant Him Peace — to Khadīja (6)", "tr": "Hz. Hatice ile Evliliği — Sallallâhu Aleyhi ve Sellem — (6)"}
META = {"pages": "174", "en": "he was glad of the pact even after the Mission: «I would not give it up for red camels; were I called to it in Islam I would answer»; they swore to give back what was taken and that no wrongdoer should overpower the wronged (s1–s3)",
        "tr": "bi'setten sonra da bu ahitle sevinirdi: «Onu kırmızı develere değişmem; İslâm'da ona çağrılsam icabet ederdim»; alınanı sahibine iade etmeye ve hiçbir zâlimin mazluma galip gelmemesine ahdettiler (s1–s3)"}
HOCA = [("ch. 125 s2: «مَا أُحِبُّ أَنَّ لِي بِهِ حُمْرَ النَّعَمِ» — «بِهِ» read as «in exchange for it» (the ba of exchange), hanging on the fronted predicate «لِي»", "Bölüm 125 s2: «mâ uhibbu enne lî bihî humra'n-neam» — «bihî» bedel bâsı («ona karşılık») okundu, öne alınmış haber «lî»ye müteallik"),
        ("ch. 125 s3: «وَأَلَّا يَعُزَّ ظَالِمٌ مَظْلُومًا» — «يَعُزَّ» read as عَزَّهُ يَعُزُّهُ «to overpower» (the editor's note: «يعز: يغلب»), not «يُعِزَّ»", "Bölüm 125 s3: «ve ellâ yeuzze zâlimun mazlûmen» — «yeuzze», «azzehû yeuzzuhû: galip gelmek» okundu (muhakkikin notu: «يعز: يغلب»), «yuizze» değil")]
LEFT = []
HANG = lambda w, en, tr: ("بِـ«" + w + "»", "«" + en + "»", "«" + tr + "»ya")

S = [
 SEN(1, "The Messenger of Allah — Allah bless him and grant him peace — was glad of this pact, holding fast to it even after the Mission, saying:",
     "Resûlullah — sallallâhu aleyhi ve sellem — bu ahitten memnundu, bi'setten sonra bile ona sarılırdı; derdi ki:",
 [T("وَكَانَ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs"], "الْوَاوُ اسْتِئْنَافِيَّةٌ، وَكَانَ فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى الْفَتْحِ.", "The waw resumes; the defective past verb «was».", "Vâv isti'nâf içindir; nâkıs mâzî «idi».", pre=("wa",)),
  T("رَسُولُ", "rasul", "noun", ["kana-wa-akhawatuha", "idafa-definiteness"], "اسْمُ «كَانَ» مَرْفُوعٌ بِالضَّمَّةِ، مُضَافٌ.", "The noun of كَانَ, in raf', annexed.", "Kâne'nin ismi, merfû, muzâf."), ALLAH_J(), *SAW(),
  T("مُغْتَبِطًا", "mughtabit", "noun", ["kana-wa-akhawatuha", "ism-fail", "form-viii-verbs"], "خَبَرُ «كَانَ» مَنْصُوبٌ بِالْفَتْحَةِ — اسْمُ فَاعِلٍ مِنَ «اغْتَبَطَ».", "The predicate of كَانَ, in nasb: «glad» (the active participle of اِغْتَبَطَ).", "Kâne'nin haberi, mansûb: «memnun» («iğtabata»nın ism-i fâili)."),
  T("بِهٰذَا", "bi", "prep", ["huruf-jarr", "asma-al-ishara-wa-sighuha"], "الْبَاءُ حَرْفُ جَرٍّ، وَهٰذَا اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ" + J("بِـ«مُغْتَبِطًا»") + ".", "The ba with «this», in the seat of jarr — the phrase hangs on «glad».", "Bâ ve «hâzâ», mahallen mecrûr — câr-mecrûr «muğtabitan»a müteallik.", segs=[("بِ", "bi", "prep"), ("هٰذَا", "hadha", "pron")]),
  T("الْحِلْفِ", "hilf-hr", "noun", ["badal"], "بَدَلٌ مِنِ اسْمِ الْإِشَارَةِ مَجْرُورٌ بِالْكَسْرَةِ.", "A substitute for the demonstrative, in jarr: «(this) pact».", "İsm-i işaretten bedel, mecrûr: «(bu) ahit».", p="،"),
  T("مُتَمَسِّكًا", "mutamassik", "noun", ["kana-wa-akhawatuha", "ism-fail", "form-v-verbs"], "خَبَرٌ ثَانٍ لِـ«كَانَ» مَنْصُوبٌ بِالْفَتْحَةِ.", "A second predicate of كَانَ, in nasb: «holding fast».", "Kâne'nin ikinci haberi, mansûb: «sarılan»."),
  JP("بِهِ", "bi", "هِ", ("مُتَمَسِّكًا", "holding fast", "mutemessiken"), ("الْحِلْفِ", "the pact", "ahit"), "to it", "ona"),
  T("حَتَّى", "hatta", "part", ["ila-hatta-fi-wal-ba-fil-kafiya"], "حَرْفُ ابْتِدَاءٍ بِمَعْنَى الْغَايَةِ (حَتَّى بَعْدَ …: «even after»)، لَا عَمَلَ لَهُ.", "حَتَّى «even», a particle of the utmost limit, governing nothing here.", "«Hattâ» gaye bildiren ibtidâ harfi («bile»), burada amel etmez."),
  T("بَعْدَ", "bada", "noun", ["maful-fih", "idafa-definiteness"], "ظَرْفُ زَمَانٍ مَنْصُوبٌ بِالْفَتْحَةِ، مُضَافٌ، مُتَعَلِّقٌ بِـ«مُتَمَسِّكًا».", "An adverb of time «after», in nasb, annexed — it hangs on «holding fast».", "Zaman zarfı «sonra», mansûb, muzâf — «mutemessiken»e müteallik."),
  MI("الْبِعْثَةِ", "bitha", "the Mission", "bi'set"),
  T("يَقُولُ", "qala", "verb", ["hollow-verbs", "mudari-marfu", "hal"], "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ.", "A present verb in raf' «saying»; its doer the hidden «he» — the clause is a hal.", "Merfû muzâri «der»; fâili gizli «hüve» — cümle hâldir.", p=":")]),
 SEN(2, "«I witnessed in the house of ʿAbd Allāh ibn Judʿān a pact I would not exchange for red camels; were I called to it in Islam, I would answer.»",
     "«Abdullah b. Cüd'ân'ın evinde öyle bir ahde şahit oldum ki onu kırmızı develere değişmem; İslâm'da ona çağrılsam icabet ederdim.»",
 [*Q([T("لَقَدْ", "qad", "part", ["qad-harf", "al-qasam-wal-shart-fil-kafiya"], "اللَّامُ وَاقِعَةٌ فِي جَوَابِ قَسَمٍ مُقَدَّرٍ، وَقَدْ حَرْفُ تَحْقِيقٍ — وَالْكَلَامُ الْمَحْكِيُّ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ.", "The lam of an understood oath; قَدْ affirms — the quoted words are what he said.", "Takdir edilen kasemin lâmı; «kad» tahkîk — mekūlü'l-kavl."),
  T("شَهِدْتُ", "shahida", "verb", ["thulathi-mujarrad-babs", "al-bariz-al-muttasil"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِتَاءِ الْفَاعِلِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ رَفْعٍ فَاعِلٌ.", "A past verb «I witnessed», built on sukun for the ta of the doer, which is its doer.", "Fâil tâsı sebebiyle sükûn üzere mebnî mâzî «şahit oldum»; tâ fâil.", segs=[("شَهِدْ", "shahida", "verb"), ("تُ", "pron-1s", "pron")]),
  P_("فِي", "fi", "in", "-de"),
  MJ("دَارِ", "dar", "فِي", HANG("شَهِدْتُ", "witnessed", "şehidtu"), "the house of", ("evi", "fî"), mudaf=True),
  MI("عَبْدِ", "abd", "ʿAbd (Allāh)", "Abd", note=("، مُضَافٌ", ", annexed", ", muzâf")), ALLAH_J(),
  T("بْنِ", "ibn", "noun", ["naat-sifa", "idafa-definiteness"], "نَعْتٌ لِـ«عَبْدِ» مَجْرُورٌ بِالْكَسْرَةِ، مُضَافٌ.", "An adjective of «ʿAbd (Allāh)», in jarr, annexed: «son of».", "«Abd»in na'tı, mecrûr, muzâf: «oğlu»."),
  T("جُدْعَانَ", "judan", "propn", ["idafa-definiteness", "mamnu-min-sarf"], "مُضَافٌ إِلَيْهِ مَجْرُورٌ بِالْفَتْحَةِ نِيَابَةً عَنِ الْكَسْرَةِ لِأَنَّهُ مَمْنُوعٌ مِنَ الصَّرْفِ لِلْعَلَمِيَّةِ وَزِيَادَةِ الْأَلِفِ وَالنُّونِ.", "The second term, in jarr by the fatha — a diptote: «Judʿān».", "Muzâfun ileyh, gayr-i munsarif olduğu için fetha ile mecrûr: «Cüd'ân»."),
  T("حِلْفًا", "hilf-hr", "noun", ["maful-bihi"], "مَفْعُولٌ بِهِ مَنْصُوبٌ بِالْفَتْحَةِ.", "The object, in nasb: «a pact».", "Mef'ûlün bih, mansûb: «bir ahit».", p="،"),
  T("مَا", "ma-nafiya", "part", ["anwa-ma", "jumla-sifa"], "حَرْفُ نَفْيٍ لَا عَمَلَ لَهُ — وَالْجُمْلَةُ بَعْدَهُ فِي مَحَلِّ نَصْبٍ نَعْتٌ لِـ«حِلْفًا».", "مَا «not», governing nothing — the clause after it is an adjective of «a pact».", "«Mâ» nefy harfi — sonraki cümle «hılfen»in na'tı."),
  T("أُحِبُّ", "ahabba", "verb", ["form-iv-verbs", "doubled-verbs", "mudari-marfu"], "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ وُجُوبًا تَقْدِيرُهُ: أَنَا.", "A present verb in raf' «I would like»; its doer the necessarily hidden «I».", "Merfû muzâri «isterim»; fâili vücûben gizli «ene»."),
  T("أَنَّ", "anna", "part", ["inna-wa-akhawatuha", "mawadi-fath-anna"], "حَرْفُ تَوْكِيدٍ وَنَصْبٍ — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«أُحِبُّ».", "أَنَّ «that» — the masdar is the object of «I would like».", "«Enne» — masdar «uhibbu»nun mef'ûlü."),
  T("لِي", "li", "prep", ["huruf-jarr", "al-bariz-al-muttasil", "inna-wa-akhawatuha"], "اللَّامُ حَرْفُ جَرٍّ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ" + J("بِمَحْذُوفٍ خَبَرِ «أَنَّ» مُقَدَّمٌ") + ".", "The lam with «me» — the phrase is the fronted predicate of أَنَّ: «(that) I have».", "Lâm ve «yâ» zamiri — câr-mecrûr «enne»nin öne alınmış mahzûf haberine müteallik.", segs=[("لِ", "li", "prep"), ("ي", "pron-1s", "pron")]),
  JP("بِهِ", "bi", "هِ", ("لِي", "I have", "lî"), ("الْحِلْفِ", "the pact", "ahit"), "in exchange for it", "ona karşılık"),
  T("حُمْرَ", "ahmar", "noun", ["inna-wa-akhawatuha", "jam-taksir", "idafa-definiteness"], "اسْمُ «أَنَّ» مُؤَخَّرٌ مَنْصُوبٌ بِالْفَتْحَةِ، مُضَافٌ — جَمْعُ «أَحْمَرَ».", "The noun of أَنَّ, placed after, in nasb, annexed: «the red ones of» (plural of أَحْمَر).", "«Enne»nin sonraya bırakılmış ismi, mansûb, muzâf: «kırmızıları» («ahmer»in cemi)."),
  MI("النَّعَمِ", "naam-camels", "camels (the choicest of wealth)", "develer", p="،"),
  T("وَلَوْ", "law", "part", ["huruf-al-shart-fil-kafiya"], "الْوَاوُ عَاطِفَةٌ، وَلَوْ حَرْفُ شَرْطٍ غَيْرُ جَازِمٍ.", "The waw conjoins; لَوْ «if (it were)», a conditional letter that does not put verbs in jazm.", "Vâv atıf; «lev» cezmetmeyen şart harfi.", pre=("wa",)),
  T("أُدْعَى", "daa", "verb", ["naqis-verbs", "naib-al-fail", "mudari-marfu"], "فِعْلٌ مُضَارِعٌ مَبْنِيٌّ لِلْمَجْهُولِ مَرْفُوعٌ بِضَمَّةٍ مُقَدَّرَةٍ عَلَى الْأَلِفِ لِلتَّعَذُّرِ، وَنَائِبُ الْفَاعِلِ ضَمِيرٌ مُسْتَتِرٌ وُجُوبًا تَقْدِيرُهُ: أَنَا — وَالْجُمْلَةُ فِعْلُ الشَّرْطِ.", "A present verb in the passive «I were called», in raf' by a damma estimated on the alif; its deputy doer the hidden «I» — the verb of the condition.", "Elif üzerinde takdîrî damme ile merfû meçhul muzâri «çağrılsam»; nâib-i fâili gizli «ene» — şart fiili."),
  JP("بِهِ", "bi", "هِ", ("أُدْعَى", "were called", "ud'â"), ("الْحِلْفِ", "the pact", "ahit"), "to it", "ona"),
  P_("فِي", "fi", "in", "-de"),
  MJ("الْإِسْلَامِ", "islam", "فِي", HANG("أُدْعَى", "were called", "ud'â"), "Islam", ("İslâm", "fî")),
  T("لَأَجَبْتُ", "ajaba", "verb", ["form-iv-verbs", "hollow-verbs", "al-bariz-al-muttasil"], "اللَّامُ وَاقِعَةٌ فِي جَوَابِ «لَوْ»، وَأَجَبْتُ فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِتَاءِ الْفَاعِلِ، وَالتَّاءُ فَاعِلٌ — وَالْجُمْلَةُ جَوَابُ الشَّرْطِ لَا مَحَلَّ لَهَا.", "The lam of the answer of لَوْ; «I would answer» is a past verb built on sukun for the ta, its doer — the answer of the condition.", "«Lev» cevabı lâmı; «ecebtu» tâ sebebiyle sükûn üzere mebnî mâzî «icabet ederdim»; tâ fâil — şartın cevabı.", p=".", segs=[("لَ", "lam-jawab", "part"), ("أَجَبْ", "ajaba", "verb"), ("تُ", "pron-1s", "pron")])], kind="hadith")]),
 SEN(3, "They swore alliance to give back the surpluses to their owners, and that no wrongdoer should overpower one wronged.",
     "Fazla alınanı sahiplerine geri vermeye ve hiçbir zâlimin bir mazluma galip gelmemesine ahitleştiler.",
 [VW("تَحَالَفُوا", "tahalafa", ["form-vi-verbs"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الضَّمِّ لِاتِّصَالِهِ بِوَاوِ الْجَمَاعَةِ، وَالْوَاوُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ رَفْعٍ فَاعِلٌ يَعُودُ عَلَى أَهْلِ الْحِلْفِ، وَالْأَلِفُ فَارِقَةٌ — وَالْجُمْلَةُ مُسْتَأْنَفَةٌ.", "«they swore alliance», built on damma for the waw of the group (the men of the pact), its doer — a new clause.", "«tehâlefû» cemi vâvı sebebiyle damme üzere mebnî; vâv (ahit ehli) fâil — müste'nef cümle."),
  P_("عَلَى", "ala", "to, on", "üzerine"),
  T("أَنْ", "an-masdariyya", "part", ["an-masdariyya", "nawasib-wa-jawazim-al-mudari"], "حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ — وَالْمَصْدَرُ الْمُؤَوَّلُ مَجْرُورٌ بِـ«عَلَى»، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«تَحَالَفُوا».", "The masdar-making أَنْ — the masdar is in jarr by عَلَى, hanging on «swore alliance».", "Masdar ve nasb harfi «en» — masdar «alâ» ile mecrûr, «tehâlefû»ya müteallik."),
  T("يَرُدُّوا", "radda", "verb", ["doubled-verbs", "nawasib-wa-jawazim-al-mudari", "afal-khamsa"], "فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«أَنْ» وَعَلَامَةُ نَصْبِهِ حَذْفُ النُّونِ، وَالْوَاوُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ رَفْعٍ فَاعِلٌ، وَالْأَلِفُ فَارِقَةٌ.", "A present verb in nasb after أَنْ by the dropping of the nun «give back»; the waw its doer.", "«en» ile nûnun düşmesiyle mansûb muzâri «iade etmek»; vâv fâil.", segs=[("يَرُدُّو", "radda", "verb"), ("ا", "pron-3mp", "pron")]),
  T("الْفُضُولَ", "fudul", "noun", ["maful-bihi", "jam-taksir"], "مَفْعُولٌ بِهِ مَنْصُوبٌ بِالْفَتْحَةِ — جَمْعُ «فَضْلٍ»: مَا أُخِذَ فَوْقَ الْحَقِّ.", "The object, in nasb: «the surpluses» (what was taken beyond the right).", "Mef'ûlün bih, mansûb: «fazlalar» (haktan fazla alınan)."),
  P_("عَلَى", "ala", "to", "-e"),
  MJ("أَهْلِهَا", "ahl", "عَلَى", HANG("يَرُدُّوا", "give back", "yeruddû"), "their owners", ("sahipleri", "alâ"), p="،", enc="هَا"),
  T("وَأَلَّا", "an-masdariyya", "part", ["atf-nasaq", "an-masdariyya", "la-nafiya"], "الْوَاوُ عَاطِفَةٌ، وَأَنْ حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ أُدْغِمَتْ نُونُهُ فِي لَامِ «لَا» النَّافِيَةِ — وَالْمَصْدَرُ الْمُؤَوَّلُ مَعْطُوفٌ عَلَى الْمَصْدَرِ قَبْلَهُ.", "The waw conjoins; أَنْ «that» (its nun merged into the lam) with the negating لَا: «that … not» — the masdar is conjoined to the one before.", "Vâv atıf; «en» (nûnu «lâ»nın lâmına idgam edilmiş) ve nefy «lâ»sı — masdar öncekine ma'tûf.", segs=[("وَ", "wa", "conj"), ("أَ", "an-masdariyya", "part"), ("لَّا", "la-nafiya", "part")]),
  T("يَعُزَّ", "azza-overcome", "verb", ["doubled-verbs", "nawasib-wa-jawazim-al-mudari"], "فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«أَنْ» وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ، وَفَاعِلُهُ بَعْدَهُ؛ وَعَزَّهُ يَعُزُّهُ: غَلَبَهُ.", "A present verb in nasb after أَنْ «overpower»; its doer follows.", "«en» ile mansûb muzâri «galip gelmek»; fâili sonra gelir."),
  T("ظَالِمٌ", "zalim", "noun", ["fail", "ism-fail"], "فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ.", "The doer, in raf': «a wrongdoer».", "Fâil, merfû: «bir zâlim»."),
  T("مَظْلُومًا", "mazlum", "noun", ["maful-bihi", "ism-maful"], "مَفْعُولٌ بِهِ مَنْصُوبٌ بِالْفَتْحَةِ.", "The object, in nasb: «one wronged».", "Mef'ûlün bih, mansûb: «bir mazlum».", p=".")]),
]
NEW = {
 "mughtabit": NN("مُغْتَبِط", "غ ب ط", "glad, well pleased (ism fāʿil of اِغْتَبَطَ)", "memnun, sevinçli", level=6),
 "mutamassik": NN("مُتَمَسِّك", "م س ك", "holding fast (بِ: to)", "sıkıca sarılan", level=5),
 "naam-camels": NN("نَعَم", "ن ع م", "camels, grazing livestock; حُمْرُ النَّعَمِ: red camels, the choicest wealth", "develer, sağmal hayvanlar; humru'n-neam: kırmızı develer (en değerli mal)", level=5),
 "tahalafa": NV("تَحَالَفَ", "ح ل ف", "VI", "to swear alliance together", "ant içerek ittifak etmek", level=6),
 "azza-overcome": NV("عَزَّ", "ع ز ز", "I", "to overpower, to get the better of (عَزَّهُ يَعُزُّهُ)", "galip gelmek, alt etmek", level=6),
}
def _azza():
    """عَزَّ يَعُزُّ «to overpower» — the paradigm of رَدَّ يَرُدُّ (the same bāb, doubled) on the shelf, its letters ر → ع and د → ز"""
    import json as _j
    for d in sorted((ROOT / "content/samples").iterdir()):
        f = d / "morphology.json"
        if f.exists():
            v = _j.loads(f.read_text(encoding="utf-8")).get("verbs", {}).get("radda")
            if v:
                e = _j.loads(_j.dumps(v, ensure_ascii=False).replace("ر", "ع").replace("د", "ز"))
                e["bab"], e["wazn"] = v["bab"], v["wazn"]
                e["note"] = "عَزَّهُ يَعُزُّهُ عَزًّا: غَلَبَهُ — مُضَاعَفٌ مِنْ بَابِ نَصَرَ (عَلَى مِثَالِ رَدَّ يَرُدُّ)."
                return e
    raise KeyError("radda")
V = {"tahalafa": SG.derived(SG.B6, SG.W6, "َ", "تَحَالَف", "تَحَالَف", "تَحَالَف", "تَحَالُف", "مُتَحَالِف", None, None, None, "تَحَالَفَ الْقَوْمُ يَتَحَالَفُونَ: تَعَاهَدُوا عَلَى النُّصْرَةِ."),
     "azza-overcome": _azza()}
