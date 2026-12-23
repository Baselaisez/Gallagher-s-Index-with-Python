"""Author content/samples/adhkiya-al-hidaa-wa-al-samaka — the kite and the fish (v376-STO).

RECEIVED TEXT, VERBATIM: Ibn al-Jawzī, Kitāb al-Adhkiyāʾ (Shamela 6938), p. 243 (Shamela p. 240), the chapter on what is told of the wit of
animals: research/sources/adhkiya-al-hidaa-wa-al-samaka-src.txt.
Run: python3 tools/authoring/author_adhkiya_al_hidaa_wa_al_samaka.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories376_common import *

SLUG = "adhkiya-al-hidaa-wa-al-samaka"
KITE = ("الْحِدَأَةِ", "the kite", "çaylak"); FISH = ("السَّمَكَةِ", "the fish", "balık")
TELL = ("الرُّوَاةِ", "those who tell it", "anlatanlar")
TITLES = [{"ar": "الْحِدَأَةُ وَالسَّمَكَةُ", "en": "The Kite and the Fish", "tr": "Çaylak ile Balık"}]
S1 = [
 SEN(1, "They said: A kite caught a fish, and was about to swallow it.", "Dediler ki: Bir çaylak bir balık avladı ve onu yutmaya yeltendi.",
 [QALU(TELL),
  VERB("وَصَادَتْ", "sada-hunt", "mt", g=["hollow-verbs"], doer_after=True, pre=("wa-isti",)),
  NOUN("حِدَأَةٌ", "hidaa", "fail"), NOUN("سَمَكَةً", "samaka", "maful", p="،"),
  VERB("فَهَمَّتْ", "hamma-intend", "mt", g=["doubled-verbs"], hid="هِيَ", ref=KITE, pre=("fa",)),
  NOUN("بِبَلْعِهَا", "bal-swallow", "majr", pre=("bi",), enc="هَا", ref=FISH, note=HG(hg("هَمَّتْ", "was about to", "«hemmet»e")), p=".")]),
 SEN(2, "It said: «Do not do it; for if you eat me, I will not fill you.", "Balık dedi ki: «Yapma! Çünkü beni yersen seni doyurmam.",
 [QALAT_HID(FISH, pre=("fa",)),
  PART("لَا", "la-nahiya", "حَرْفُ نَهْيٍ وَجَزْمٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "لَا forbids, and puts the verb in jazm.", "«Lâ» nehiy ve cezm harfi.", ["la-nahiya"]),
  VERB("تَفْعَلِي", "faala", "unhy", g=["afal-khamsa"], cl=MAQUL, p="،"),
  INNA_P("فَإِنَّكِ", "inna", enc="كِ", ref=KITE, pre=("fa-isti",)),
  PART("إِنْ", "in-shartiyya", "حَرْفُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ.", "إِنْ «if», a particle of condition that gives jazm.", "«İn» şart ve cezm harfi.", ["in-shartiyya"]),
  VERB("أَكَلْتِينِي", "akala", "mti", g=["mahmuz-verbs"], enc="نِي", encref=FISH,
       note=("، وَالْيَاءُ بَعْدَ التَّاءِ لِلْإِشْبَاعِ — لُغَةٌ أَثْبَتَهَا النَّصُّ الْمَطْبُوعُ، وَالْأَكْثَرُ: أَكَلْتِنِي", " — the ya after the ta only lengthens its kasra, a usage the print keeps; the common form is أَكَلْتِنِي", " — tâdan sonraki yâ işbâ içindir; baskının koruduğu bir lügattır, yaygını «ekeltinî»"), cl=SHART_JAZM),
  LAM_J(),
  VERB("أُشْبِعْكِ", "ashbaa", "uj", form="form-iv-verbs", hid="أَنَا", ref=FISH, enc="كِ", encref=KITE,
       cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ جَزْمٍ جَوَابُ الشَّرْطِ، وَجُمْلَةُ الشَّرْطِ وَالْجَوَابِ فِي مَحَلِّ رَفْعٍ خَبَرُ إِنَّ", "; the clause answers the condition, in the seat of jazm, and condition and answer together are the predicate of إِنَّ", "; cümle şartın cevabı, mahallen meczûm; şart ile cevap birlikte inne'nin haberidir"), p=".")]),
 SEN(3, "Rather, make me swear by whatever you like: I will bring you a fish every day.»", "Bunun yerine bana dilediğin şeyle yemin ettir: Sana her gün bir balık getiririm.»",
 [PART("وَلَكِنِ", "lakin", "حَرْفُ اسْتِدْرَاكٍ مَبْنِيٌّ عَلَى السُّكُونِ، وَحُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ.", "«but», the lightened particle of correction, which governs nothing; its nūn takes a kasra because two quiescents meet.", "«lâkin», amel etmeyen istidrâk harfi; iki sâkin karşılaştığı için nûnu kesre aldı.", ["atf-nasaq"], pre=("wa",)),
  VERB("اسْتَحْلِفِينِي", "istahlafa", "amry", g=["imperative-amr"], form="form-x-verbs", enc="نِي", encref=FISH),
  PART("بِمَا", "bi", "الْبَاءُ حَرْفُ جَرٍّ، وَمَا اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«اسْتَحْلِفِينِي».", "The ba is a jarr letter; مَا «what», a relative, in the seat of jarr; the phrase hangs on «make me swear».", "Bâ cer harfi; «mâ» ism-i mevsûl, mahallen mecrûr; câr-mecrûr «istahlifînî»ye müteallik.", ["huruf-jarr", "ism-mawsul"], pre=("bi",), s="ma-mawsula", spos="pron"),
  VERB("شِئْتِ", "shaa", "mti", g=["hollow-verbs", "mahmuz-verbs"], cl=SILA_, p="،"),
  INNA_P("إِنَّنِي", "inna", enc="نِي", ref=FISH),
  VERB("آتِيكِ", "ata", "uy", g=["naqis-verbs", "mahmuz-verbs"], hid="أَنَا", ref=FISH, enc="كِ", encref=KITE, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ إِنَّ، وَجُمْلَةُ «إِنَّنِي …» هِيَ الْمَحْلُوفُ عَلَيْهِ", "; the clause is the predicate of إِنَّ, and «I will …» is what is sworn", "; cümle inne'nin haberi; «innenî …» cümlesi üzerine yemin edilen sözdür")),
  NOUN("كُلَّ", "kull", "zarf", mudaf=True, note=(" — نَائِبٌ عَنْ ظَرْفِ الزَّمَانِ لِإِضَافَتِهِ إِلَيْهِ، مُتَعَلِّقٌ بِـ«آتِيكِ»", " — standing for the adverb of time it is annexed to; it hangs on «bring you»", " — muzâf olduğu zaman zarfının yerini tutar; «âtîki»ye müteallik")),
  NOUN("يَوْمٍ", "yawm", "mi"),
  NOUN("بِسَمَكَةٍ", "samaka", "majr", pre=("bi",), note=HG(hg("آتِيكِ", "bring you", "«âtîki»ye")), p=".")]),
 SEN(4, "She opened her mouth to make it swear, and it slipped away from her.", "Çaylak ona yemin ettirmek için ağzını açtı, balık da ondan kayıp gitti.",
 [VERB("فَفَتَحَتْ", "fataha", "mt", hid="هِيَ", ref=KITE, pre=("fa",)),
  NOUN("فَاهَا", "fam", "maful", sign="5", enc="هَا", ref=KITE),
  VERB("لِتُحَلِّفَهَا", "hallafa", "uslam", g=["lam-taleel"], form="form-ii-verbs", hid="هِيَ", ref=KITE, enc="هَا", encref=FISH, pre=("li-taleel",),
       cl=(" — وَالْجَارُّ وَالْمَصْدَرُ الْمُؤَوَّلُ مُتَعَلِّقَانِ بِـ«فَتَحَتْ»", "; the lam and the maṣdar hang on «opened»", "; lâm ile masdar «fetehat»e müteallik"), p="،"),
  VERB("فَانْسَابَتْ", "insaba", "mt", g=["hollow-verbs"], form="form-vii-verbs", hid="هِيَ", ref=FISH, pre=("fa",)),
  PRON_J("مِنْهَا", "min", "هَا", hg("انْسَابَتْ", "slipped away", "«insâbet»e"), ref=KITE, p=".")]),
 SEN(5, "She said: «Come back!»", "Çaylak: «Geri dön!» dedi.",
 [QALAT_HID(KITE, pre=("fa",)), VERB("ارْجِعِي", "rajaa", "amry", g=["imperative-amr"], cl=MAQUL, p=".")]),
 SEN(6, "It said: «I saw no good in my coming to you, that I should come again.»", "Balık dedi ki: «Sana gelişimde bir hayır görmedim ki bir daha geleyim.»",
 [QALAT_HID(FISH, pre=("fa",)), MA_NAFIYA(),
  VERB("رَأَيْتُ", "raa", "mtu", g=["naqis-verbs", "mahmuz-verbs"], cl=MAQUL),
  PREPT("فِي", "fi", hg("رَأَيْتُ", "saw", "«raeytü»ye")),
  NOUN("مَجِيئِي", "maji", "majr", by="فِي", sign="ya", enc="ي", ref=FISH),
  PRON_J("إِلَيْكِ", "ila", "كِ", hg("مَجِيئِي", "my coming", "«mecîî»ye"), ref=KITE),
  NOUN("خَيْرًا", "khayr", "maful"),
  VERB("فَأَعُودَ", "ada-return", "usfa", g=["hollow-verbs"], hid="أَنَا", ref=FISH, pre=("fa-sabab",), p=".")]),
]
NEW = {
 "hidaa": NN("حِدَأَة", "ح د أ", "a kite (the bird of prey)", "çaylak", level=3),
 "samaka": NN("سَمَكَة", "س م ك", "a fish (one of سَمَك)", "bir balık (سَمَك'in tekili)", level=1),
 "bal-swallow": NN("بَلْع", "ب ل ع", "swallowing (maṣdar of بَلَعَ)", "yutma («belea»nın masdarı)", level=3),
 "istahlafa": NV("اِسْتَحْلَفَ", "ح ل ف", "X", "to ask for an oath, to make (someone) swear", "yemin istemek, yemin ettirmek", level=4),
 "insaba": NV("اِنْسَابَ", "س ي ب", "VII", "to slip away, to glide off", "kayıp gitmek, süzülmek", level=4),
}
V_NEW = {
 "istahlafa": SG.derived(SG.B10, SG.W10, "َ", "اِسْتَحْلَف", "سْتَحْلِف", "اِسْتَحْلِف", "اِسْتِحْلَاف", "مُسْتَحْلِف", "مُسْتَحْلَف", "اُسْتُحْلِفَ", "يُسْتَحْلَفُ", "اِسْتَحْلَفَهُ: طَلَبَ مِنْهُ أَنْ يَحْلِفَ."),
 "insaba": LIKE("inhala", [("ه", "س"), ("ل", "ب")], bab="الْبَابُ السَّابِعُ: اِنْفَعَلَ يَنْفَعِلُ اِنْفِعَالًا", masdar="اِنْسِيَاب", ismFail="مُنْسَاب", ismMaful=None, note="أَجْوَفُ يَائِيٌّ مِنْ بَابِ الِانْفِعَالِ، لَازِمٌ: اِنْسَابَتِ الْحَيَّةُ وَالسَّمَكَةُ: مَضَتْ مُسْرِعَةً."),
}
GLOSS_HERE = {"ashbaa": ("to fill, to satisfy with food (Form IV of شَبِعَ)", "doyurmak («şebia»nın if'âli)")}
LEMMA_HERE = {}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "سَمَكَةٌ تَعِدُ الْحِدَأَةَ بِسَمَكَةٍ كُلَّ يَوْمٍ", "en": "A caught fish promises the kite a fish a day", "tr": "Yakalanan balık çaylağa her gün bir balık vaat eder"},
    "adhkiya", ("ص ٢٤٣ (صَفْحَةُ الشَّامِلَةِ ٢٤٠)", "p. 243 (Shamela p. 240)", "s. 243 (Şâmile s. 240)"),
    ("مِنْ «قَالُوا: وَصَادَتْ حِدَأَةٌ سَمَكَةً» إِلَى «خَيْرًا فَأَعُودَ»", "one whole tale, from «قالوا وصادت حدأة سمكة» to «خيرا فأعود»", "«قالوا وصادت حدأة سمكة»den «خيرا فأعود»ye kadar tam bir hikâye"),
    kept=[("«أَكَلْتِينِي» بِالْيَاءِ", "«أكلتيني» with its ya", "«أكلتيني» yâsıyla")],
    hoca=[("«أكلتيني»: the ya after the ta of the addressed woman read as a lengthened kasra (ishbāʿ), as the print has it; the common form is «أَكَلْتِنِي»", "«أكلتيني»: muhâtaba tâsından sonraki yâ, baskıdaki gibi işbâ okundu; yaygını «أَكَلْتِنِي»"),
          ("«لتحلفها» vowelled لِتُحَلِّفَهَا (Form II); لِتُحْلِفَهَا (Form IV) means the same", "«لتحلفها» لِتُحَلِّفَهَا (tef'îl) harekelendi; لِتُحْلِفَهَا (if'âl) aynı anlamdadır"),
          ("«فأعود» in nasb after the fāʾ al-sababiyya", "«فأعود» sebebiyye fâsından sonra mansûb okundu")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
