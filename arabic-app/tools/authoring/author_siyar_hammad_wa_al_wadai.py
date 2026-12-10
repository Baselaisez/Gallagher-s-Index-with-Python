"""Author content/samples/siyar-hammad-wa-al-wadai — «وَدَائِعُ أَبِي حَنِيفَةَ», on the shelf «الْأَخْبَار وَالتَّرَاجِم» (v371-A).

RECEIVED TEXT, VERBATIM: al-Dhahabī, Siyar aʿlām al-nubalāʾ (the Risāla edition as Shamela 10906 carries it), the entry on Abū Ḥanīfa (no. 163),
vol. 6 p. 403: ONE contiguous run of al-Dhahabī's lines — his son Ḥammād and the deposits, «وَابْنُهُ الفَقِيْهُ حَمَّادُ بنُ أَبِي حَنِيْفَةَ» … «عِنْدَ
أَمِيْنٍ». Imported verbatim in v371-I: research/sources/siyar-hammad-wa-al-wadai-src.txt; the witness (Dār al-Ḥadīth, Shamela 22669, 6/460–461)
in -witness.txt. The print's vowels are kept (siyar_layers proves it and lists the vowels we add).
Run: python3 tools/authoring/author_siyar_hammad_wa_al_wadai.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from imports371_common import *

SLUG = "siyar-hammad-wa-al-wadai"
AH = ("أَبِي حَنِيفَةَ", "Abū Ḥanīfa", "Ebû Hanîfe")
HM = ("حَمَّادٍ", "Ḥammād", "Hammâd")
QD = ("الْقَاضِي", "the judge", "kadı")
WD = ("الْوَدَائِعِ", "the deposits", "emanetler")
TITLES = [{"ar": "وَدَائِعُ أَبِي حَنِيفَةَ", "en": "Abū Ḥanīfa's deposits", "tr": "Ebû Hanîfe'nin emanetleri"}]
S1 = [
 SEN(1, "And his son, the jurist Ḥammād ibn Abī Ḥanīfa, was a man of knowledge, religion, righteousness and complete scrupulousness.",
     "Oğlu fakih Hammâd b. Ebî Hanîfe ilim, din, salâh ve tam bir vera' sahibiydi.",
 [NOUN("وَابْنُهُ", "ibn", "mubt", enc="هُ", ref=AH, pre=("wa-isti",)),
  NOUN("الْفَقِيهُ", "faqih", "naat", "raf", of=("ابْنُهُ", "his son", "oğlu")),
  NAME("حَمَّادُ", "hammad-name", "badal", "raf", of=("ابْنُهُ", "his son", "oğlu"), note=NT), BN("raf", ("حَمَّادُ", "Ḥammād", "Hammâd")),
  NOUN("أَبِي", "ab", "mi", sign="5", mudaf=True), NAME("حَنِيفَةَ", "hanifa", "mi", dipt="tanith", p="،"),
  VERB("كَانَ", "kana", "m", form="kana-wa-akhawatuha", g=["hollow-verbs"], hid="هُوَ", ref=HM,
       note=(" — نَاقِصٌ، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ", " — defective; its noun is hidden", " — nâkıs; ismi gizli"), cl=KH_MUB_CL),
  NOUN("ذَا", "dhu", "khk", sign="5", mudaf=True, note=(" — بِمَعْنَى صَاحِبٍ", " — meaning «possessor of»", " — «sahibi» anlamında")),
  NOUN("عِلْمٍ", "ilm", "mi", p="،"), NOUN("وَدِينٍ", "din", "atf", "jarr", pre=("wa",), p="،"), NOUN("وَصَلَاحٍ", "salah", "atf", "jarr", pre=("wa",), p="،"),
  NOUN("وَوَرَعٍ", "wara-piety", "atf", "jarr", pre=("wa",)), NOUN("تَامٍّ", "tamm", "naat", "jarr", of=("وَرَعٍ", "scrupulousness", "vera'"), p=".")]),
 SEN(2, "When his father died, there were many deposits in his keeping, their owners absent;",
     "Babası vefat ettiğinde yanında pek çok emanet vardı; sahipleri ise ortada yoktu.",
 [PART("لَمَّا", "lamma", "ظَرْفٌ بِمَعْنَى «حِينَ» مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مُتَعَلِّقٌ بِجَوَابِهِ، مُضَافٌ إِلَى الْجُمْلَةِ بَعْدَهُ.",
       "An adverb meaning «when», built on sukūn in the seat of nasb, hanging on its answer, annexed to the clause after it.", "«-ınca» anlamında zarf, mahallen mansûb; cevabına müteallik, sonraki cümleye muzâf.", ["maful-fih"]),
  VERB("تُوُفِّيَ", "tawaffa", "p", form="form-v-verbs", g=["naqis-verbs", "al-majhul-fil-kafiya"], doer_after=True, cl=LAMMA_SHART),
  NOUN("وَالِدُهُ", "walid-father", "naib", enc="هُ", ref=HM, p="،"),
  VERB("كَانَ", "kana", "m", form="kana-wa-akhawatuha", g=["hollow-verbs"], note=(" — نَاقِصٌ", " — defective", " — nâkıs"), cl=JAWAB_LAMMA),
  NOUN("عِنْدَهُ", "inda", "zarf", enc="هُ", ref=HM, note=(" — ظَرْفٌ مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرِ كَانَ مُقَدَّمٍ", " — an adverb hanging on the omitted predicate of kāna, put first", " — kâne'nin öne alınmış mahzûf haberine müteallik zarf")),
  NOUN("وَدَائِعُ", "wadia-deposit", "ismk", dipt="muntaha", note=(" — مُؤَخَّرٌ، وَهُوَ جَمْعُ وَدِيعَةٍ", " — put after; plural of وَدِيعَة", " — sonraya bırakılmış; vedîa'nın çoğulu")),
  NOUN("كَثِيرَةٌ", "kathir", "naat", "raf", of=("وَدَائِعُ", "deposits", "emanetler"), p="،"),
  NOUN("وَأَهْلُهَا", "ahl", "mubt", enc="هَا", ref=WD, pre=("wa-hal",)),
  NOUN("غَائِبُونَ", "ghaib", "khabar", sign="smp", g=["ism-fail"], note=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ", " — the clause is a ḥāl, in the seat of nasb", " — cümle hâl, mahallen mansûb"), p="؛")]),
 SEN(3, "so Ḥammād carried them to the magistrate for him to take charge of them;",
     "Hammâd da onları teslim alsın diye hâkime götürdü;",
 [VERB("فَنَقَلَهَا", "naqala", "m", enc="هَا", encref=WD, doer_after=True, pre=("fa",)), NAME("حَمَّادٌ", "hammad-name", "fail"),
  PREPT("إِلَى", "ila", H("بِـ«نَقَلَ»", "«carried»", "«nakale»ye")), NOUN("الْحَاكِمِ", "hakim-ruler", "majr"),
  tok("لِيَتَسَلَّمَهَا", "tasallama", "verb", ["lam-taleel", "nawasib-wa-jawazim-al-mudari", "form-v-verbs", "al-bariz-al-muttasil"],
      "اللَّامُ لِلتَّعْلِيلِ حَرْفُ جَرٍّ، وَيَتَسَلَّمَ فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِأَنْ مُضْمَرَةٍ بَعْدَ اللَّامِ وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى الْحَاكِمِ، وَهَا ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ يَعُودُ عَلَى الْوَدَائِعِ — وَالْمَصْدَرُ الْمُؤَوَّلُ مَجْرُورٌ بِاللَّامِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«نَقَلَ».",
      "The lam of purpose, a jarr letter; «to take charge of» is in nasb by a hidden أَنْ after the lam; its doer is the hidden «he» (the magistrate); «hā» (the deposits) its object — the maṣdar is in jarr by the lam, the phrase hanging on «carried».",
      "Ta'lîl lâmı, cer harfi; «yetesellema» lâmdan sonra gizli «en» ile mansûb; fâili gizli «hüve» (hâkim); «hâ» (emanetler) mef'ûlün bih — masdar lâm ile mecrûr, câr-mecrûr «nakale»ye müteallik.",
      segments=[seg("لِ", "lam-taleel", "part"), seg("يَتَسَلَّمَ", "tasallama", "verb"), seg("هَا", "pron-3fs", "pron")], punct="؛")]),
 SEN(4, "but he said: No — leave them with you, for you are worthy of them.",
     "Hâkim: Hayır, sende kalsın; çünkü sen buna ehilsin, dedi.",
 [QALA_HID(("الْحَاكِمِ", "the magistrate", "hâkim"), pre=("fa",)),
  PART("بَلْ", "bal", "حَرْفُ إِضْرَابٍ مَبْنِيٌّ عَلَى السُّكُونِ، يَرُدُّ مَا أَرَادَهُ حَمَّادٌ: لَا أَتَسَلَّمُهَا، بَلْ دَعْهَا.", "بَلْ «no — rather», a particle that turns away from what Ḥammād wanted: «I will not take them; rather leave them».",
       "«Bel» idrâb harfi; Hammâd'ın istediğini reddeder: «onları almam, bilakis bırak».", ["aw-imma-am-la-bal-lakin-fil-kafiya"]),
  VERB("دَعْهَا", "da-leave", "amr", g=["mithal-verbs"], enc="هَا", encref=WD, note=(" — مِنْ «وَدَعَ» وَحُذِفَتْ فَاؤُهُ (الْوَاوُ)", " — from وَدَعَ, its first radical (the waw) dropped", " — «vede'a»dan; fâ'ül-fiili (vâv) düşmüştür")),
  NOUN("عِنْدَكَ", "inda", "zarf", enc="كَ", ref=HM, note=(" — ظَرْفُ مَكَانٍ مُتَعَلِّقٌ بِـ«دَعْ»", " — an adverb of place hanging on «leave»", " — «da'»a müteallik mekân zarfı"), p="،"),
  PART("فَإِنَّكَ", "inna", "الْفَاءُ لِلتَّعْلِيلِ، وَإِنَّ حَرْفُ تَوْكِيدٍ وَنَصْبٍ، وَالْكَافُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ اسْمُ إِنَّ، يَعُودُ عَلَى حَمَّادٍ.",
       "The fa gives the reason; إِنَّ «indeed» with the attached «you» (Ḥammād) its noun, in the seat of nasb.", "Fâ ta'lîl içindir; «inne» te'kîd ve nasb harfi; bitişik «sen» (Hammâd) ismi, mahallen mansûb.",
       ["inna-wa-akhawatuha", "al-bariz-al-muttasil"], pre=("fa",), enc="كَ"),
  NOUN("أَهْلٌ", "ahl", "khinna", note=(" — أَيْ: أَهْلٌ لِلْأَمَانَةِ", " — i.e. worthy of the trust", " — yani emanete ehil"), p=".")]),
 SEN(5, "He said: Weigh them and take them over, so that my father's charge may be cleared of them; then do what you think fit.",
     "Hammâd dedi ki: Onları tart ve teslim al ki babamın zimmeti onlardan kurtulsun; sonra uygun gördüğünü yap.",
 [QALA_HID(HM, pre=("fa",)),
  VERB("زِنْهَا", "wazana", "amr", g=["mithal-verbs"], enc="هَا", encref=WD, note=(" — مِنْ «وَزَنَ يَزِنُ» وَحُذِفَتْ فَاؤُهُ (الْوَاوُ)", " — from وَزَنَ يَزِنُ, its first radical (the waw) dropped", " — «vezene yezinu»dan; fâ'ül-fiili (vâv) düşmüştür"), p="،"),
  VERB("وَاقْبِضْهَا", "qabada", "amr", enc="هَا", encref=WD, pre=("wa",)),
  PART("حَتَّى", "hatta", "حَرْفُ غَايَةٍ وَجَرٍّ، وَبَعْدَهُ «أَنْ» مُضْمَرَةٌ تَنْصِبُ الْمُضَارِعَ — وَالْمَصْدَرُ الْمُؤَوَّلُ مَجْرُورٌ بِـ«حَتَّى»، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«اقْبِضْ».",
       "حَتَّى «so that», a jarr letter with أَنْ understood after it, putting the verb in nasb; the phrase hangs on «take over».", "«Hattâ» gâye ve cer harfi; ardından gizli «en» muzâriyi nasbeder; câr-mecrûr «ikbıd»a müteallik.",
       ["huruf-jarr", "nawasib-wa-jawazim-al-mudari"], pos="prep"),
  VERB("تَبْرَأَ", "bariaa", "us", g=["mahmuz-verbs"], doer_after=True, note=(" — مَنْصُوبٌ بِأَنْ مُضْمَرَةٍ بَعْدَ «حَتَّى»", " — in nasb by أَنْ understood after حَتَّى", " — «hattâ»dan sonra gizli «en» ile mansûb")),
  PRON_J("مِنْهَا", "min", "هَا", H("بِـ«تَبْرَأَ»", "«be cleared»", "«tebra'e»ye"), ref=WD),
  NOUN("ذِمَّةُ", "dhimma", "fail", mudaf=True), NOUN("الْوَالِدِ", "walid-father", "mi", note=(" — أَيْ: وَالِدِي", " — i.e. my father", " — yani babam"), p="،"),
  PART("ثُمَّ", "thumma", "حَرْفُ عَطْفٍ لِلتَّرْتِيبِ وَالتَّرَاخِي مَبْنِيٌّ عَلَى الْفَتْحِ.", "ثُمَّ «then», a conjunction of order with an interval.", "«Sümme» tertip ve terâhî için atıf harfi.", ["atf-nasaq"], pos="conj"),
  VERB("افْعَلْ", "faala", "amr"),
  PART("مَا", "ma-mawsula", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«افْعَلْ».", "A relative noun «what», built on sukūn, in the seat of nasb as the object of «do».",
       "İsm-i mevsûl «mâ», sükûn üzere mebnî, «if'al»in mef'ûlü olarak mahallen mansûb.", ["ism-mawsul", "maful-bihi"], pos="pron"),
  VERB("تَرَى", "raa", "ua", g=["mahmuz-verbs", "naqis-verbs"], hid="أَنْتَ", ref=QD,
       cl=(SILA_[0] + "، وَالْعَائِدُ مَحْذُوفٌ: تَرَاهُ", SILA_[1] + "; the pronoun returning to it is left out («you think it»)", SILA_[2] + "; âid mahzûf: «onu görürsün»"), p=".")]),
 SEN(6, "The judge did so, and spent days weighing and counting them;",
     "Kadı bunu yaptı ve günlerce onları tartıp hesaplamakla uğraştı;",
 [VERB("فَفَعَلَ", "faala", "m", doer_after=True, pre=("fa",)),
  NOUN("الْقَاضِي", "qadi", "fail", sign="manq", g=["ism-fail", "ism-maqsur-manqus"], note=(" — وَهُوَ الْحَاكِمُ الْمَذْكُورُ", " — the magistrate named before", " — adı geçen hâkim")),
  PART("ذٰلِكَ", "dhalika", "اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ، وَاللَّامُ لِلْبُعْدِ وَالْكَافُ لِلْخِطَابِ.", "A demonstrative «that», built, in the seat of nasb as the object; the lam marks distance and the kāf address.",
       "İşaret ismi «zâlike», mebnî, mahallen mansûb mef'ûlün bih; lâm uzaklık, kâf hitap içindir.", ["asma-al-ishara-wa-sighuha"], pos="pron", p="،"),
  VERB("وَبَقِيَ", "baqiya", "m", g=["naqis-verbs"], hid="هُوَ", ref=QD, pre=("wa",)),
  PREPT("فِي", "fi", H("بِـ«بَقِيَ»", "«spent (time)»", "«bakıye»ye")), NOUN("وَزْنِهَا", "wazn", "majr", enc="هَا", ref=WD, g=["masdar"]),
  NOUN("وَحِسَابِهَا", "hisab", "atf", "jarr", enc="هَا", ref=WD, pre=("wa",)),
  NOUN("أَيَّامًا", "yawm", "zarf", note=(" — ظَرْفُ زَمَانٍ مُتَعَلِّقٌ بِـ«بَقِيَ»، وَهُوَ جَمْعُ يَوْمٍ", " — an adverb of time hanging on «spent»; plural of يَوْم", " — «bakıye»ye müteallik zaman zarfı; yevm'in çoğulu"), p="؛")]),
 SEN(7, "and Ḥammād kept out of sight, and did not appear until the judge had deposited them with a trustworthy man.",
     "Hammâd da gizlendi; kadı onları güvenilir birinin yanına emanet bırakıncaya kadar ortaya çıkmadı.",
 [VERB("وَاسْتَتَرَ", "istatara", "m", form="form-viii-verbs", doer_after=True, pre=("wa",)), NAME("حَمَّادٌ", "hammad-name", "fail", p="،"),
  PART("فَمَا", "ma-nafiya", "الْفَاءُ عَاطِفَةٌ، وَمَا حَرْفُ نَفْيٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا عَمَلَ لَهُ.", "The fa conjoins; مَا negates, governing nothing.", "Fâ atıf; «mâ» nefy harfi, amel etmez.", ["anwa-ma"], pre=("fa",)),
  VERB("ظَهَرَ", "zahara", "m", hid="هُوَ", ref=HM),
  PART("حَتَّى", "hatta", "حَرْفُ ابْتِدَاءٍ وَغَايَةٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا عَمَلَ لَهُ، وَالْجُمْلَةُ بَعْدَهُ ابْتِدَائِيَّةٌ.", "حَتَّى «until», a particle of beginning and limit; it governs nothing, and the clause after it opens afresh.",
       "«Hattâ» ibtidâ ve gâye harfi, amel etmez; sonraki cümle ibtidâiyyedir.", ["huruf-jarr"]),
  VERB("أَوْدَعَهَا", "awdaa", "m", form="form-iv-verbs", g=["mithal-verbs"], enc="هَا", encref=WD, doer_after=True,
       cl=(" — وَالْجُمْلَةُ ابْتِدَائِيَّةٌ لَا مَحَلَّ لَهَا", "; the clause opens afresh and has no seat", "; cümle ibtidâiyyedir, mahalli yoktur")),
  NOUN("الْقَاضِي", "qadi", "fail", sign="manq", g=["ism-fail", "ism-maqsur-manqus"]),
  NOUN("عِنْدَ", "inda", "zarf", mudaf=True, note=(" — ظَرْفُ مَكَانٍ مُتَعَلِّقٌ بِـ«أَوْدَعَ»", " — an adverb of place hanging on «deposited»", " — «evdea»ya müteallik mekân zarfı")),
  NOUN("أَمِينٍ", "amin", "mi", p=".")]),
]
CHAPS = [S1]
NEW_GLOSS = {
 "wara-piety": NN("وَرَع", "و ر ع", "scrupulousness, godly caution (keeping clear of the doubtful)", "vera', şüpheliden sakınma", level=4),
 "wadia-deposit": NN("وَدِيعَة", "و د ع", "a deposit, a thing left in trust (pl. وَدَائِع)", "emanet, vedîa (çoğ. vedâi')", level=4),
 "bariaa": NV("بَرِئَ", "ب ر أ", "I", "to be clear of, to be freed (of a debt or blame) (بَرِئَ مِنْ)", "-den beri olmak, (borç ya da kusurdan) kurtulmak"),
}
V_NEW = {"bariaa": LIKE("zamia", [("ظ([ًٌٍَُِّْ]*)م", "ب\\1ر")], masdar="بَرَاءَة", ismFail="بَرِيء", note="لَازِمٌ مَهْمُوزُ اللَّامِ مِنْ بَابِ سَمِعَ: بَرِئَ مِنَ الدَّيْنِ يَبْرَأُ بَرَاءَةً: خَلَصَ مِنْهُ.")}
GLOSS_HERE = {"hammad-name": ("Ḥammād — here Ḥammād, the son of Abū Ḥanīfa (d. 176 AH)", "Hammâd — burada Ebû Hanîfe'nin oğlu Hammâd (ö. 176)")}
_bad, OURS = siyar_layers(SLUG, CHAPS)
assert not _bad, ("a printed vowel changed", _bad)
WDIFF = witness_diff(SLUG)
HOCA = [("«الْحَاكِم» and «الْقَاضِي» read as the same man (the narration moves from one word to the other)", "«el-hâkim» ve «el-kâdî» aynı kişi olarak okundu (anlatım bir kelimeden ötekine geçer)"),
        ("«بَلْ» at the head of the magistrate's reply turns away from Ḥammād's unspoken request («I will not take them»)", "hâkimin cevabının başındaki «bel», Hammâd'ın söylenmemiş isteğinden döner"),
        ("«حَتَّى أَوْدَعَهَا» — «حَتَّى» a particle of beginning before a past verb (no seat for its clause)", "«hattâ evdeahâ» — mâzîden önce ibtidâ harfi «hattâ» (cümlesinin mahalli yok)"),
        ("«ذِمَّةُ الْوَالِدِ» — «the father's charge», i.e. Ḥammād's father; the article stands for the pronoun", "«zimmetü'l-vâlid» — babanın zimmeti, yani Hammâd'ın babası; harf-i târif zamir yerinde")]
MANIFEST = manifest_siyar(SLUG, 4, {"ar": "وَدَائِعُ أَبِي حَنِيفَةَ", "en": "Abū Ḥanīfa's Deposits", "tr": "Ebû Hanîfe'nin Emanetleri"},
  {"ar": "حَمَّادٌ يَرُدُّ الْأَمَانَاتِ", "en": "Ḥammād returns the trusts", "tr": "Hammâd emanetleri teslim eder"},
  "the entry on Abū Ḥanīfa al-Nuʿmān ibn Thābit (no. 163)", "Ebû Hanîfe en-Nu'mân b. Sâbit maddesi (no. 163)", "تَرْجَمَةُ أَبِي حَنِيفَةَ النُّعْمَانِ بْنِ ثَابِتٍ (رَقْمُ ١٦٣)", 6, "403", "vol. 6, pp. 460–461",
  "from «وَابْنُهُ الفَقِيْهُ حَمَّادُ بنُ أَبِي حَنِيْفَةَ» to «عِنْدَ أَمِيْنٍ» — al-Dhahabī's own words on Ḥammād and his father's deposits",
  "«وَابْنُهُ الفَقِيْهُ حَمَّادُ بنُ أَبِي حَنِيْفَةَ»den «عِنْدَ أَمِيْنٍ»e kadar — Zehebî'nin Hammâd ve babasının emanetleri hakkındaki kendi sözleri",
  "مِنْ «وَابْنُهُ الْفَقِيهُ حَمَّادُ بْنُ أَبِي حَنِيفَةَ» إِلَى «عِنْدَ أَمِينٍ»", OURS, WDIFF, hoca=HOCA, isnad=False)
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
