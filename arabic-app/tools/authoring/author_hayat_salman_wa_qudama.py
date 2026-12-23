"""Author content/samples/hayat-salman-wa-qudama — «سَلْمَانُ يَسُفُّ الْخُوصَ», on the shelf «الْأَخْبَار وَالتَّرَاجِم» (v373-SRC).

RECEIVED TEXT, VERBATIM: al-Kāndhlawī, Ḥayāt al-Ṣaḥāba (ed. Bashshār ʿAwwād Maʿrūf, al-Risāla 1999; Shamela 8528), vol. 3 p. 346 (Shamela p. 1380),
bāb 10 «باب أخلاق الصحابة وشمائلهم», after the heading «صور من تواضع سلمان الفارسي رضي الله عنه»: ONE paragraph, the compiler's «وأخرج أبو نُعَيم في
الحلية عن سلامة العجلي قال: …» to Salmān's «أحبه الله.» Imported verbatim in v371-H: research/sources/hayat-salman-wa-qudama-src.txt.
The e-text's vowels are kept (hayat373_common.finish proves it and lists the vowels we add).
Run: python3 tools/authoring/author_hayat_salman_wa_qudama.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from hayat373_common import *

SLUG = "hayat-salman-wa-qudama"
SAL = ("سَلَامَةَ الْعِجْلِيِّ", "Salāma al-ʿIjlī", "Selâme el-İclî")
NEP = ("ابْنِ أُخْتِهِ قُدَامَةَ", "his nephew Qudāma", "yeğeni Kudâme")
SLM = ("سَلْمَانَ", "Salmān", "Selmân")
MAQ = (" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ", "; the clause is what is said, in the seat of nasb", "; cümle mekūlü'l-kavl, mahallen mansûb")
AN_M = lambda: PART("أَنْ", "an-masdariyya", "حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "The maṣdar-making أَنْ, which puts the verb in nasb.", "Masdar ve nasb harfi «en».", ["an-masdariyya", "nawasib-wa-jawazim-al-mudari"])
TITLES = [{"ar": "سَلْمَانُ يَسُفُّ الْخُوصَ", "en": "Salmān Weaving Palm-Leaves", "tr": "Selmân Hurma Yaprağı Örüyor"}]
S1 = [
 SEN(1, "Abū Nuʿaym reported in the Ḥilya from Salāma al-ʿIjlī; he said:", "Ebû Nuaym «el-Hilye»de Selâme el-İclî'den rivayet etti; dedi ki:",
 [AKHRAJA(),
  NOUN("أَبُو", "ab", "fail", sign="5", mudaf=True),
  NAME("نُعَيْمٍ", "nuaym", "mi"),
  PREPT("فِي", "fi", H("بِـ«أَخْرَجَ»", "«reported»", "«ahrace»ye")),
  NAME("الْحِلْيَةِ", "hilya-awliya", "majr", by="فِي", note=(" — أَيْ: كِتَابِهِ «حِلْيَةِ الْأَوْلِيَاءِ»", " — that is, his book «Ḥilyat al-awliyāʾ»", " — yani «Hilyetü'l-evliyâ» adlı kitabı")),
  AN(hang=H("بِـ«أَخْرَجَ»", "«reported»", "«ahrace»ye")),
  NAME("سَلَامَةَ", "salama-alam", "majr", by="عَنْ", dipt="tanith"),
  NOUN("الْعِجْلِيِّ", "ijli", "naat", "jarr", pos="propn", of=("سَلَامَةَ", "Salāma", "Selâme")),
  QALA_HID(SAL)]),
 SEN(2, "A nephew of mine, called Qudāma, came from the desert,", "Kudâme denen bir kız kardeşimin oğlu çölden geldi;",
 [VERB("جَاءَ", "jaa", "m", g=["hollow-verbs", "mahmuz-verbs"], doer_after=True),
  NOUN("ابْنُ", "ibn", "fail", mudaf=True),
  NOUN("أُخْتٍ", "ukht", "mi"),
  PRON_J("لِي", "li", "ي", H("بِمَحْذُوفٍ نَعْتٍ لِـ«أُخْتٍ»", "an omitted adjective of «sister»", "«uht»un mahzûf na'tına"), ref=("الْمُتَكَلِّمِ", "the speaker", "konuşan")),
  PREPT("مِنَ", "min", H("بِـ«جَاءَ»", "«came»", "«câe»ye")),
  NOUN("الْبَادِيَةِ", "badiya", "majr", by="مِنْ"),
  X("يُقَالُ", "qala", "verb", ["hollow-verbs", "naib-al-fail", "jumla-sifa"], "فِعْلٌ مُضَارِعٌ مَبْنِيٌّ لِلْمَجْهُولِ مَرْفُوعٌ بِالضَّمَّةِ، وَنَائِبُ الْفَاعِلِ «قُدَامَةُ» بَعْدَهُ (لَفْظُ الِاسْمِ الْمَقُولِ) — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ نَعْتٌ لِـ«ابْنُ».",
    "A present verb in the passive, in raf': «(who) is called»; its deputy doer is «Qudāma» after it (the name said) — the clause is an adjective of «a son».", "Meçhul muzâri, merfû: «denilir»; nâib-i fâili sonraki «Kudâme» (söylenen isim) — cümle «ibn»in sıfatı, mahallen merfû."),
  PRON_J("لَهُ", "li", "هُ", H("بِـ«يُقَالُ»", "«is called»", "«yukālü»ye"), ref=("ابْنِ الْأُخْتِ", "the nephew", "yeğen")),
  NAME("قُدَامَةُ", "qudama", "naib", dipt="tanith", p="،")]),
 SEN(3, "and he said to me: I would love to meet Salmān al-Fārisī (may Allah the Exalted be pleased with him) and greet him.", "bana: Selmân-ı Fârisî'ye (Allah Teâlâ ondan razı olsun) kavuşup ona selâm vermek isterim, dedi.",
 [QALA_HID(("قُدَامَةَ", "Qudāma", "Kudâme"), p=None, pre=("fa",)),
  PRON_J("لِي", "li", "ي", H("بِـ«قَالَ»", "«said»", "«kâle»ye"), ref=("الْمُتَكَلِّمِ", "the speaker", "konuşan"), p=":"),
  VERB("أُحِبُّ", "ahabba", "u", form="form-iv-verbs", g=["doubled-verbs"], hid="أَنَا", cl=MAQ),
  AN_M(),
  VERB("أَلْقَى", "laqiya", "us", g=["naqis-verbs"], hid="أَنَا", note=(" — وَالْفَتْحَةُ مُقَدَّرَةٌ عَلَى الْأَلِفِ لِلتَّعَذُّرِ", " — the fatḥa estimated on the alif", " — fetha elif üzerinde takdîrî"),
       cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«أُحِبُّ»", "; the maṣdar it makes is the object of «I would love»", "; te'vîlî masdar «uhibbu»nun mef'ûlü, mahallen mansûb")),
  NAME("سَلْمَانَ", "salman", "maful", dipt="nun"),
  NOUN("الْفَارِسِيَّ", "farisi", "naat", "nasb", pos="propn", of=("سَلْمَانَ", "Salmān", "Selmân")),
  *RADI("هُ", taala=True),
  VERB("فَأُسَلِّمَ", "sallama", "usatf", form="form-ii-verbs", hid="أَنَا", pre=("fa",)),
  PRON_J("عَلَيْهِ", "ala", "هِ", H("بِـ«أُسَلِّمَ»", "«greet»", "«üsellime»ye"), ref=SLM, p="،")]),
 SEN(4, "So we went out to him, and found him at al-Madāʾin; he was at that time in command of twenty thousand;", "Onun yanına çıktık; onu Medâin'de bulduk; o gün yirmi bin kişinin başındaydı;",
 [VERB("فَخَرَجْنَا", "kharaja", "mna", pre=("fa",)),
  PRON_J("إِلَيْهِ", "ila", "هِ", H("بِـ«خَرَجْنَا»", "«we went out»", "«haracnâ»ya"), ref=SLM),
  VERB("فَوَجَدْنَاهُ", "wajada", "mna", g=["mithal-verbs"], enc="هُ", encref=SLM, pre=("fa",)),
  NAME("بِالْمَدَائِنِ", "madain", "majr", pre=("bi",), note=(" — وَجُرَّ بِالْكَسْرَةِ لِدُخُولِ «أَلْ» عَلَيْهِ وَهُوَ عَلَى صِيغَةِ مُنْتَهَى الْجُمُوعِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«وَجَدْنَاهُ»",
       " — it takes the kasra because the article is on it, though it is on the furthest plural pattern; the phrase hangs on «we found him»", " — müntehe'l-cumû' sîgasında olduğu hâlde «el» girdiği için kesre ile mecrûr; câr-mecrûr «vecednâhu»ya müteallik")),
  PART("وَهُوَ", "huwa", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، يَعُودُ عَلَى سَلْمَانَ.", "«he» (Salmān), a detached pronoun, built, in the seat of raf' as the mubtadaʾ.",
       "«hüve» (Selmân) munfasıl zamir, mebnî, mahallen merfû mübtedâ.", ["al-hal-jumla-wa-rabituha", "al-mabni-wal-mudmar"], pre=("wa-hal",), pos="pron"),
  tok("يَوْمَئِذٍ", "yawmaidhin", "noun", ["maful-fih", "al-ghayat-wa-baqiyyat-al-zuruf-al-mabniyya"],
      "ظَرْفُ زَمَانٍ مَنْصُوبٌ بِالْفَتْحَةِ، مُضَافٌ، وَإِذْ ظَرْفٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ، وَالتَّنْوِينُ عِوَضٌ عَنِ الْجُمْلَةِ الْمَحْذُوفَةِ — وَهُوَ مُتَعَلِّقٌ بِالْخَبَرِ الْمَحْذُوفِ.",
      "An adverb of time, in nasb, annexed to إِذْ (built, in the seat of jarr; its tanwīn stands for the clause left out): «at that time» — it hangs on the omitted predicate.",
      "Zaman zarfı, mansûb, «iz»e muzâf («iz» mebnî, mahallen mecrûr; tenvini hazfedilen cümlenin yerine): «o gün» — mahzûf habere müteallik.",
      segments=[seg("يَوْمَ", "yawm", "noun"), seg("ئِذٍ", "idh", "noun")]),
  PREPT("عَلَى", "ala", H("بِمَحْذُوفٍ خَبَرِ الْمُبْتَدَإِ (أَيْ: أَمِيرٌ عَلَى …)، وَجُمْلَةُ «وَهُوَ …» فِي مَحَلِّ نَصْبٍ حَالٌ", "the omitted predicate («in command of»), and the clause «while he …» is a ḥāl",
       "mahzûf habere («… başında»); «ve hüve …» cümlesi hâl, mahallen mansûb")),
  NOUN("عِشْرِينَ", "ishrun", "majr", by="عَلَى", sign="bn"),
  NOUN("أَلْفًا", "alf", "tamyiz", p="،")]),
 SEN(5, "and we found him on a couch, weaving palm-leaves; and we greeted him.", "Onu bir sedir üzerinde hurma yaprağı örerken bulduk ve ona selâm verdik.",
 [VERB("وَوَجَدْنَاهُ", "wajada", "mna", g=["mithal-verbs"], enc="هُ", encref=SLM, pre=("wa",)),
  PREPT("عَلَى", "ala", H("بِمَحْذُوفٍ حَالٍ مِنَ الْهَاءِ", "an omitted ḥāl of «him»", "zamirden mahzûf hâle")),
  NOUN("سَرِيرٍ", "sarir", "majr", by="عَلَى"),
  VERB("يَسُفُّ", "saffa-weave", "u", g=["doubled-verbs"], hid="هُوَ", ref=SLM, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ ثَانِيَةٌ مِنَ الْهَاءِ", "; the clause is a second ḥāl of «him»", "; cümle zamirden ikinci hâl")),
  NOUN("خُوصًا", "khus", "maful", p="،"),
  VERB("فَسَلَّمْنَا", "sallama", "mna", form="form-ii-verbs", pre=("fa",)),
  PRON_J("عَلَيْهِ", "ala", "هِ", H("بِـ«سَلَّمْنَا»", "«we greeted»", "«sellemnâ»ya"), ref=SLM, p="،")]),
 SEN(6, "I said: O Abū ʿAbd Allāh, this is a nephew of mine who has come to me from the desert, and he would love to greet you.", "Dedim ki: Ey Ebû Abdullah, bu, çölden yanıma gelen kız kardeşimin oğludur; sana selâm vermek istedi.",
 [VERB("قُلْتُ", "qala", "mtu", g=["hollow-verbs"], cl=QALA_W, p=":"),
  YA(),
  NOUN("أَبَا", "ab", "munada", sign="5", mudaf=True, note=(" — كُنْيَةُ سَلْمَانَ", " — Salmān's kunya", " — Selmân'ın künyesi")),
  NOUN("عَبْدِ", "abd", "mi", mudaf=True),
  ALLAH_MI(p="،"),
  ISHARA_T("هٰذَا", "hadha", "فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ", "in the seat of raf' as the mubtadaʾ", "mahallen merfû mübtedâ"),
  NOUN("بْنُ", "ibn", "khabar", mudaf=True, note=(" — وَرُسِمَ بِلَا أَلِفِ الْوَصْلِ كَمَا فِي النَّصِّ، وَالْقِيَاسُ «ابْنُ» هُنَا إِذْ لَيْسَ بَيْنَ عَلَمَيْنِ", " — written without its alif as the e-text has it; the rule writes «ابْنُ» here, not standing between two names",
       " — metindeki gibi vasl elifi olmadan yazıldı; iki alem arasında olmadığından kural burada «ابْنُ» yazar")),
  NOUN("أُخْتٍ", "ukht", "mi"),
  PRON_J("لِي", "li", "ي", H("بِمَحْذُوفٍ نَعْتٍ لِـ«أُخْتٍ»", "an omitted adjective of «sister»", "«uht»un mahzûf na'tına"), ref=("الْمُتَكَلِّمِ", "the speaker", "konuşan")),
  VERB("قَدِمَ", "qadima", "m", hid="هُوَ", ref=NEP, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ نَعْتٌ لِـ«ابْنُ أُخْتٍ»", "; the clause is an adjective of «a nephew», in the seat of raf'", "; cümle «ibnü uht»ün sıfatı, mahallen merfû")),
  PRON_J("عَلَيَّ", "ala", "يَّ", H("بِـ«قَدِمَ»", "«has come»", "«kadime»ye"), ref=("الْمُتَكَلِّمِ", "the speaker", "konuşan")),
  PREPT("مِنَ", "min", H("بِـ«قَدِمَ»", "«has come»", "«kadime»ye")),
  NOUN("الْبَادِيَةِ", "badiya", "majr", by="مِنْ"),
  VERB("فَأَحَبَّ", "ahabba", "m", form="form-iv-verbs", g=["doubled-verbs"], hid="هُوَ", ref=NEP, pre=("fa",)),
  AN_M(),
  VERB("يُسَلِّمَ", "sallama", "us", form="form-ii-verbs", hid="هُوَ", ref=NEP, cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«أَحَبَّ»", "; the maṣdar it makes is the object of «he would love»", "; te'vîlî masdar «ehabbe»nin mef'ûlü")),
  PRON_J("عَلَيْكَ", "ala", "كَ", H("بِـ«يُسَلِّمَ»", "«greet»", "«yüsellime»ye"), ref=SLM, p="،")]),
 SEN(7, "He said: And upon him be peace and the mercy of Allah.", "Dedi ki: Ona da selâm ve Allah'ın rahmeti olsun.",
 [QALA_HID(SLM),
  PRON_J("وَعَلَيْهِ", "ala", "هِ", H("بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ", "an omitted predicate put first", "öne alınmış mahzûf habere"), ref=NEP, pre=("wa-isti",)),
  NOUN("السَّلَامُ", "salam", "mubtm"),
  NOUN("وَرَحْمَةُ", "rahma", "atf", "raf", mudaf=True, pre=("wa",), of=("السَّلَامُ", "peace", "selâm")),
  ALLAH_MI(p="،")]),
 SEN(8, "I said: he claims that he loves you. He said: May Allah love him.", "Dedim ki: Seni sevdiğini söylüyor. Dedi ki: Allah da onu sevsin.",
 [VERB("قُلْتُ", "qala", "mtu", g=["hollow-verbs"], cl=QALA_W),
  VERB("يَزْعُمُ", "zaama-claim", "u", g=["zanna-wa-akhawatuha"], hid="هُوَ", ref=NEP, cl=MAQ),
  PART("أَنَّهُ", "anna", "حَرْفُ تَوْكِيدٍ وَنَصْبٍ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ اسْمُ «أَنَّ» — وَ«أَنَّ» وَمَا بَعْدَهَا سَدَّتْ مَسَدَّ مَفْعُولَيْ «يَزْعُمُ».",
       "أَنَّ «that», a particle of emphasis; the attached «he» is its noun — «that» with what follows stands for the two objects of «claims».", "«Enne» te'kîd ve nasb harfi; bitişik zamir ismi — «enne» ve sonrası «yez'umu»nun iki mef'ûlünün yerini tutar.",
       ["inna-wa-akhawatuha", "zanna-wa-akhawatuha", "mawadi-fath-anna"], enc="هُ"),
  VERB("يُحِبُّكَ", "ahabba", "u", form="form-iv-verbs", g=["doubled-verbs"], hid="هُوَ", enc="كَ", encref=SLM, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «أَنَّ»", "; the clause is the predicate of anna, in the seat of raf'", "; cümle «enne»nin haberi, mahallen merfû"), p="،"),
  QALA_HID(SLM),
  VERB("أَحَبَّهُ", "ahabba", "m", form="form-iv-verbs", g=["doubled-verbs"], enc="هُ", encref=NEP, doer_after=True,
       cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ، وَهِيَ دُعَاءٌ فِي صُورَةِ الْإِخْبَارِ", "; the clause is what is said — a prayer in the form of a statement", "; cümle mekūlü'l-kavl — haber sûretinde duâ")),
  ALLAH_FAIL(p=".")]),
]
NEW = {
 "hilya-awliya": NP("الْحِلْيَة", "al-Ḥilya — Abū Nuʿaym al-Iṣbahānī's «Ḥilyat al-awliyāʾ», lives of the pious", "el-Hilye — Ebû Nuaym el-İsfahânî'nin «Hilyetü'l-evliyâ»sı, sâlihlerin hayatı", level=5),
 "salman": NP("سَلْمَان", "Salmān al-Fārisī — the Persian Companion, later governor of al-Madāʾin", "Selmân-ı Fârisî — İranlı sahâbî, sonra Medâin valisi", level=2),
 "farisi": NP("الْفَارِسِيّ", "al-Fārisī — «the Persian» (a nisba)", "el-Fârisî — «İranlı» (nisbe)", level=3),
 "qudama": NP("قُدَامَة", "Qudāma — a man's name", "Kudâme — bir erkek adı", level=4),
 "madain": NP("الْمَدَائِن", "al-Madāʾin — «the Cities», Ctesiphon on the Tigris, the old Persian capital", "el-Medâin — «Şehirler», Dicle üzerindeki eski Sâsânî başkenti", level=4),
 "saffa-weave": NV("سَفَّ", "س ف ف", "I", "to weave (palm-leaves) (سَفَّ الْخُوصَ يَسُفُّهُ)", "(hurma yaprağı) örmek («seffe'l-hûs yesüffühû»)", level=6),
 "khus": NN("خُوص", "خ و ص", "palm-leaves (the fronds' leaves, woven into baskets and mats)", "hurma yaprağı (sepet ve hasır örülen)", level=5),
}
_madda = None
for _f in sorted((ROOT / "content/samples").glob("*/morphology.json")):
    _v = json.loads(_f.read_text(encoding="utf-8")).get("verbs", {})
    if "madda" in _v: _madda = _v["madda"]; break
def _sf(x): return x.replace("م", "س", 1).replace("د", "ف")
_g = json.loads(json.dumps(_madda, ensure_ascii=False))
for _c in ("mazi", "mudari", "amr", "mansub", "majzum", "majzum2", "majhulMazi", "majhulMudari"):
    _g[_c] = [_sf(x) for x in _g[_c]] if isinstance(_g[_c], list) else _sf(_g[_c])
_g.update({"masdar": "سَفّ", "ismFail": "سَافّ", "ismMaful": "مَسْفُوف", "note": "مُضَاعَفٌ مِنْ بَابِ نَصَرَ: سَفَّ الْخُوصَ يَسُفُّهُ سَفًّا: نَسَجَهُ — سَفَفْتُ، يَسْفُفْنَ."})
assert _g["mazi"][0] == "سَفَّ" and _g["mudari"][0] == "يَسُفُّ" and _g["mazi"][7] == "سَفَفْتُمَا", _g
GLOSS_HERE = {"salama-alam": ("Salāma — a man's name; here Salāma al-ʿIjlī, the narrator", "Selâme — bir erkek adı; burada râvi Selâme el-İclî"),
              "ijli": ("al-ʿIjlī — the nisba to the Banū ʿIjl; here Salāma al-ʿIjlī", "el-İclî — Benû İcl'e nisbe; burada Selâme el-İclî"),
              "laqiya": ("to meet (someone); أَلْقَى: I meet", "(biriyle) karşılaşmak; «elkā»: kavuşayım"),
              "sarir": ("a couch, a raised seat (pl. سُرُر)", "sedir, yüksekçe oturak (çoğ. sürur)")}
CHAPS = [S1]
OURS = layers(SLUG, CHAPS)
MANIFEST = manifest_hayat(SLUG, 3, TITLES[0],
    {"ar": "سَلْمَانُ الْفَارِسِيُّ أَمِيرٌ عَلَى عِشْرِينَ أَلْفًا يَسُفُّ الْخُوصَ عَلَى سَرِيرٍ", "en": "Salmān al-Fārisī, in command of twenty thousand, weaves palm-leaves on his couch",
     "tr": "Yirmi bin kişinin başındaki Selmân-ı Fârisî, sedirinde hurma yaprağı örüyor"},
    "the compiler's «وأخرج أبو نُعَيم في الحلية عن سلامة العجلي قال: …» to Salmān's «أحبه الله.» — Salāma brings his nephew Qudāma to Salmān at al-Madāʾin",
    "derleyicinin «وأخرج أبو نُعَيم في الحلية عن سلامة العجلي قال: …» sözünden Selmân'ın «أحبه الله.» sözüne kadar — Selâme yeğeni Kudâme'yi Medâin'de Selmân'a götürür",
    "مِنْ قَوْلِهِ «وَأَخْرَجَ أَبُو نُعَيْمٍ فِي الْحِلْيَةِ عَنْ سَلَامَةَ الْعِجْلِيِّ قَالَ» إِلَى قَوْلِ سَلْمَانَ «أَحَبَّهُ اللهُ»",
    OURS,
    hoca=[("s4: «وَهُوَ يَوْمَئِذٍ عَلَى عِشْرِينَ أَلْفًا» — read as «in command of twenty thousand» (the phrase the predicate of an omitted «أَمِيرٌ»); other tellings give his stipend (عَطَاؤُهُ) — the sense is for the scholar",
           "s4: «ve hüve yevmeizin alâ ışrîne elfen» — «yirmi bin kişinin başında» okundu (câr-mecrûr mahzûf «emîr»e müteallik haber); başka rivayetler maaşını (atâ) anar — anlam hocaya"),
          ("s3: «أَنْ أَلْقَى سَلْمَانَ … فَأُسَلِّمَ عَلَيْهِ» — «فَأُسَلِّمَ» in naṣb, conjoined to «أَلْقَى» after «أَنْ»; rafʿ («فَأُسَلِّمُ», a new statement) is also read — the e-text leaves it bare",
           "s3: «en elkā Selmâne … fe-üsellime aleyh» — «fe-üsellime» «en»den sonraki «elkā»ya ma'tûf, mansûb; ref («fe-üsellimu», yeni cümle) de okunur — metin harekesiz bırakır"),
          ("s6: «هٰذَا بْنُ أُخْتٍ لِي» — «بن» written without its alif as the e-text has it (the rule writes «ابن» outside a chain of names); KEPT", "s6: «hâzâ bnü uhtin lî» — «بن» metindeki gibi elifsiz; kural isim zinciri dışında «ابن» yazar; KORUNDU"),
          ("s8: «قُلْتُ يَزْعُمُ» — the e-text sets no colon after «قلت» (kept); «أَحَبَّهُ اللهُ» read as a prayer in the form of a statement", "s8: «kultü yez'umu» — metin «kultü»den sonra iki nokta koymaz (korundu); «ehabbehullâh» haber sûretinde duâ okundu")],
    kept=[("«هذا بن أخت لي» بِلَا أَلِفٍ", "«هذا بن أخت لي» — «بن» without its alif (s6)", "«هذا بن أخت لي» — «بن» elifsiz (s6)")])
finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE=GLOSS_HERE, V_NEW={"saffa-weave": _g}, OURS=OURS)
