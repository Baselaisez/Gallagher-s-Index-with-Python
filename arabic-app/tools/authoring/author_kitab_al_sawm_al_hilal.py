"""Author content/samples/kitab-al-sawm-al-hilal — «رُؤْيَةُ الْهِلَالِ», the shelf «الْفِقْه» (v376-FQH).

RECEIVED TEXT, VERBATIM: al-Qudūrī (d. 428), al-Mukhtaṣar, ed. ʿUwayḍa, DKI 1997, p. 62 (Shamela 124336, p. 52), Kitāb al-ṣawm: the sighting of the
crescent and the times of the fast. research/sources/kitab-al-sawm-al-hilal-src.txt; vowels checked against al-Jawhara 1:137–139.
Run: python3 tools/authoring/author_kitab_al_sawm_al_hilal.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from fiqh376_common import *

SLUG = "kitab-al-sawm-al-hilal"
P = ("النَّاسِ", "the people", "insanlar"); HL = ("الْهِلَالِ", "the crescent", "hilâl"); MN = ("«مَنْ»", "«whoever»", "«men»"); W1 = ("الْوَاحِدِ الْعَدْلِ", "the one upright witness", "tek âdil şahit"); JM = ("جَمْعٍ", "a crowd", "topluluk")
TITLES = [{"ar": "رُؤْيَةُ الْهِلَالِ", "en": "Sighting the Crescent", "tr": "Hilâli Görmek"}]
SKY = lambda ed: [NOUN("بِالسَّمَاءِ", "sama", "majr", pre=("bi",), note=JN(HM("خَبَرِ «كَانَ» مُقَدَّمٍ", "khabar of kāna, placed first", "«kâne»nin öne alınmış haberine"))),
                  NOUN("عِلَّةٌ", "illah", "ismk", note=(" مُؤَخَّرٌ", ", placed after its khabar", ", haberinden sonraya alınmış"), p=ed)]
S1 = [
 SEN(1, "People should look for the crescent on the twenty-ninth day of Shaʿbān.", "İnsanların, Şâban'ın yirmi dokuzuncu günü hilâli gözlemesi gerekir.",
 [VERB("وَيَنْبَغِي", "inbagha", "uy", form="form-vii-verbs", g=["naqis-verbs"], pre=("wa-isti",)), NOUN("لِلنَّاسِ", "nas", "majr", pre=("li",), note=JN(HG("يَنْبَغِي", "is fitting", "yenbağî'ye"))),
  AN_M(), VERB("يَلْتَمِسُوا", "iltamasa", "u5s", form="form-viii-verbs", ref=P, cl=MAS("فَاعِلُ «يَنْبَغِي»", "is the doer of «is fitting»", "«yenbağî»nin fâili")), NOUN("الْهِلَالَ", "hilal", "maful"),
  PREPT("فِي", "fi", HG("يَلْتَمِسُوا", "look for", "yeltemisû'ya")), NOUN("الْيَوْمِ", "yawm", "majr", by="فِي"), NOUN("التَّاسِعِ", "tasi", "naat", "jarr", of=("الْيَوْمِ", "the day", "gün")),
  NOUN("وَالْعِشْرِينَ", "ishrun", "atf", "jarr", sign="smp", pre=("wa",), of=("التَّاسِعِ", "the ninth", "dokuzuncu"), g=("asma-al-adad-fil-kafiya",)), PREPT("مِنْ", "min", HM("حَالٍ مِنَ «الْيَوْمِ»", "ḥāl of «the day»", "«yevm»den hâle")), NAME("شَعْبَانَ", "shaban", "majr", by="مِنْ", dipt="nun", p=".")]),
 SEN(2, "If they see it, they fast;", "Onu görürlerse oruç tutarlar;",
 [IN(("fa",)), VERB("رَأَوْهُ", "raa", "mwa", g=["naqis-verbs", "mahmuz-verbs"], enc="هُ", encref=HL, cl=SHART), VERB("صَامُوا", "saama", "mw", g=["hollow-verbs"], cl=JAWAB, p="،")]),
 SEN(3, "and if it is hidden from them, they complete the count of Shaʿbān, thirty days, and then fast.", "göremezlerse Şâban'ı otuz güne tamamlar, sonra oruç tutarlar.",
 [IN(("wa",)), VERB("غُمَّ", "ghamma-hide", "p", g=["doubled-verbs", "naib-al-fail"], hid="هُوَ", ref=HL, cl=SHART), PRON_J("عَلَيْهِمْ", "ala", "هِمْ", HG("غُمَّ", "was hidden", "ğumme'ye"), ref=P),
  VERB("أَكْمَلُوا", "akmala", "mw", form="form-iv-verbs", cl=JAWAB), NOUN("عِدَّةَ", "idda", "maful", mudaf=True), NAME("شَعْبَانَ", "shaban", "mi", dipt="nun"),
  NOUN("ثَلَاثِينَ", "thalathun", "hal", sign="smp", g=("asma-al-adad-fil-kafiya",), note=(" مِنْ «عِدَّةَ»، أَوْ بَدَلٌ مِنْهَا", " of «the count», or badal of it", " — «iddet»ten, ya da ondan bedel")), NOUN("يَوْمًا", "yawm", "tamyiz"),
  THUMMA(), VERB("صَامُوا", "saama", "mw", g=["hollow-verbs"], p=".")]),
 SEN(4, "Whoever sees the crescent of Ramadan alone, fasts, even if the imam does not accept his testimony.", "Ramazan hilâlini tek başına gören, imam şahitliğini kabul etmese bile oruç tutar.",
 [MAN_SH(("wa-isti",)), VERB("رَأَى", "raa", "ma", g=["naqis-verbs", "mahmuz-verbs"], hid="هُوَ", ref=MN, cl=SHART), NOUN("هِلَالَ", "hilal", "maful", mudaf=True), NAME("رَمَضَانَ", "ramadan", "mi", dipt="nun"),
  NOUN("وَحْدَهُ", "wahda", "hal", enc="هُ", ref=MN), VERB("صَامَ", "saama", "m", g=["hollow-verbs"], hid="هُوَ", ref=MN, cl=JAWAB, p="،"),
  IN(("wa-hal",), note=WASL), LAM(), VERB("يَقْبَلِ", "qabila", "ujk", doer_after=True), NOUN("الْإِمَامُ", "imam", "fail"), NOUN("شَهَادَتَهُ", "shahada", "maful", enc="هُ", ref=MN, p=".")]),
 SEN(5, "When there is something in the sky that hides it, the imam accepts the testimony of one upright person to the sighting of the crescent,", "Gökte hilâli örten bir engel varsa, imam hilâlin görüldüğüne dair tek bir âdil kişinin şahitliğini kabul eder;",
 [IDHA(("wa-isti",)), KANA("كَانَ", "m", after="عِلَّةٌ", cl=SHI), *SKY(None), VERB("قَبِلَ", "qabila", "m", doer_after=True, cl=JWI), NOUN("الْإِمَامُ", "imam", "fail"), NOUN("شَهَادَةَ", "shahada", "maful", mudaf=True), NOUN("الْوَاحِدِ", "wahid", "mi"),
  NOUN("الْعَدْلِ", "adl", "naat", "jarr", of=("الْوَاحِدِ", "the one", "tek kişi")), PREPT("فِي", "fi", HG("شَهَادَةَ", "testimony", "şehâdete'ye")), NOUN("رُؤْيَةِ", "ruya", "majr", by="فِي", mudaf=True), NOUN("الْهِلَالِ", "hilal", "mi", p="،")]),
 SEN(6, "a man or a woman, free or slave.", "erkek ya da kadın, hür ya da köle olsun.",
 [NOUN("رَجُلًا", "rajul", "khk", note=(" الْمَحْذُوفَةِ مَعَ اسْمِهَا، أَيْ: كَانَ الشَّاهِدُ رَجُلًا", ", left out with its noun: «(whether the witness be) a man»", " — ismiyle birlikte mahzûf: «(şahit) erkek (olsun)»")), AW("أَوِ"), NOUN("امْرَأَةً", "imraa", "atf", "nasb", of=("رَجُلًا", "a man", "erkek"), p="،"),
  NOUN("حُرًّا", "hurr", "khk", note=(" مُقَدَّمٌ", ", placed first", ", öne alınmış")), KANA("كَانَ", "m", hid="هُوَ", ref=W1), AW(), NOUN("عَبْدًا", "abd", "atf", "nasb", of=("حُرًّا", "free", "hür"), p=".")]),
 SEN(7, "If there is nothing in the sky to hide it, his testimony is not accepted, until a large crowd see it whose report gives certain knowledge.", "Gökte engel yoksa onun şahitliği kabul edilmez; ta ki haberleri kesin bilgi veren büyük bir topluluk onu görünceye kadar.",
 [IN(("fa",)), LAM(), KANA("يَكُنْ", "uj", after="عِلَّةٌ", cl=SHART_J), *SKY("،"), LAM(), VERB("تُقْبَلْ", "qabila", "puj", g=["naib-al-fail"], doer_after=True, cl=JAWAB_J), NOUN("شَهَادَتُهُ", "shahada", "naib", enc="هُ", ref=W1),
  HATTA(HG("تُقْبَلْ", "is accepted", "tukbel'e")), VERB("يَرَاهُ", "raa", "usha", g=["naqis-verbs", "mahmuz-verbs"], enc="هُ", encref=HL, doer_after=True), NOUN("جَمْعٌ", "jam-gathering", "fail"), NOUN("كَثِيرٌ", "kathir", "naat", "raf", of=("جَمْعٌ", "a crowd", "topluluk")),
  VERB("يَقَعُ", "waqaa", "u", g=["mithal-verbs", "jumla-sifa"], doer_after=True, cl=SIFA("جَمْعٌ", "a crowd", "cem'", "رَفْعٍ", "raf'", "merfû")), NOUN("الْعِلْمُ", "ilm", "fail"), NOUN("بِخَبَرِهِمْ", "khabar", "majr", pre=("bi",), enc="هِمْ", ref=JM, note=JN(HG("يَقَعُ", "comes about", "yekau'ya")), p=".")]),
 SEN(8, "The time of the fast is from the rising of the second dawn to the setting of the sun.", "Orucun vakti, ikinci fecrin doğuşundan güneşin batışına kadardır.",
 [NOUN("وَوَقْتُ", "waqt", "mubt", pre=("wa-isti",), mudaf=True), NOUN("الصَّوْمِ", "sawm", "mi"), PREPT("مِنْ", "min", HM("خَبَرِ الْمُبْتَدَإِ", "khabar", "mübtedânın haberine")), NOUN("طُلُوعِ", "tulu", "majr", by="مِنْ", mudaf=True), NOUN("الْفَجْرِ", "fajr", "mi"),
  NOUN("الثَّانِي", "thani", "naat", "jarr", sign="manq", of=("الْفَجْرِ", "the dawn", "fecir"), note=(" — وَهُوَ الْفَجْرُ الصَّادِقُ", " — the true dawn", " — fecr-i sâdık")), PREPT("إِلَى", "ila", HM("خَبَرِ الْمُبْتَدَإِ", "khabar", "mübtedânın haberine")), NOUN("غُرُوبِ", "ghurub", "majr", by="إِلَى", mudaf=True), NOUN("الشَّمْسِ", "shams", "mi", p=".")]),
]
CHAPS = [S1]
NEW, V = new_of(CHAPS)
GLOSS_HERE = {
 "illah": ("a cause; here a thing in the sky that hides the crescent — cloud, dust or haze (fiqh)", "sebep; burada gökte hilâli örten şey — bulut, toz, sis (fıkıh)"),
 "adl": ("upright, whose testimony is good (fiqh)", "âdil, şahitliği geçerli kişi (fıkıh)"),
 "ruya": ("sighting, seeing (maṣdar)", "görme, görülme (masdar)"),
 "jam-gathering": ("a crowd, a body of people", "topluluk, cemaat"),
 "imam": ("the imam: the ruler, or the judge who acts for him (fiqh)", "imam: devlet başkanı, ya da onun adına hükmeden kadı (fıkıh)"),
 "fajr": ("dawn; the second dawn is the true one, whose light spreads along the horizon", "fecir; ikincisi, ışığı ufka yayılan fecr-i sâdıktır"),
 "idda": ("the count (of the days)", "(günlerin) sayısı"),
 "inbagha": ("to be fitting; «one should»", "gerekmek, uygun olmak"),
 "abd": ("a slave", "köle"), "hurr": ("free, not a slave", "hür, köle olmayan"),
}
MANIFEST = manifest_fiqh(SLUG, "quduri", 4, {"ar": "رُؤْيَةُ الْهِلَالِ", "en": "Sighting the Crescent", "tr": "Hilâli Görmek"},
 {"en": "From the chapter on fasting in al-Qudūrī's Mukhtaṣar: when Ramadan begins, and whose word is enough", "tr": "Kudûrî'nin Muhtasar'ındaki oruç bölümünden: Ramazan ne zaman başlar, kimin sözü yeterlidir"},
 ("كِتَابُ الصَّوْمِ، ص ٦٢", "Kitāb al-ṣawm, p. 62 (Shamela p. 52)", "Kitâbü's-savm, s. 62 (Şâmile s. 52)"),
 ("مِنْ «وَيَنْبَغِي لِلنَّاسِ» إِلَى «غُرُوبِ الشَّمْسِ»", "from «People should look for the crescent» to «the setting of the sun»", "«İnsanların hilâli gözlemesi gerekir»den «güneşin batışına kadar»a"),
 left=("مَا قَبْلَهُ فِي أَنْوَاعِ الصَّوْمِ وَالنِّيَّةِ، وَمَا بَعْدَهُ فِيمَا يُفْسِدُ الصَّوْمَ", "what stands before it on the kinds of fast and the intention, and what follows on the things that break the fast", "öncesindeki oruç çeşitleri ve niyet ile sonrasındaki orucu bozan şeyler"),
 fixes=[("عله", "عِلَّةٌ", "Jawhara 1:138")], witness=("jawhara",),
 hoca=[("«رجلا أو امرأة» is read as the khabar of an omitted «kāna», like «حرا كان أو عبدا» after it; a ḥāl is possible", "«رجلا أو امرأة», sonraki «حرا كان أو عبدا» gibi mahzûf «kâne»nin haberi okunmuştur; hâl de olabilir"),
       ("«ثلاثين» is read as a ḥāl of «عدة», or its badal", "«ثلاثين», «عدة»den hâl ya da bedel okunmuştur")])
finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE=GLOSS_HERE, V_NEW=V)
