"""Author content/samples/sabr-jabir-wa-al-bair — Jābir rides a month for one ḥadīth (v494-SAF).

RECEIVED TEXT, VERBATIM: al-Bukhārī, al-Adab al-mufrad no. 970, pp. 539–540 (Shamela 9647, pages 531–532; graded sound): research/sources/sabr-jabir-wa-al-bair-src.txt.
The package stops before the ḥadīth itself and says so; the event is not retold by us in other words.
Run: python3 tools/authoring/author_sabr_jabir_wa_al_bair.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from sabr494_common import *

SLUG = "sabr-jabir-wa-al-bair"
TITLES = [{"ar": "جَابِرٌ وَسَفَرُ شَهْرٍ", "en": "Jābir's Month on the Road", "tr": "Câbir'in Bir Aylık Yolu"}]
JA = ("جَابِرٍ", "Jābir", "Câbir"); FA = ("جَابِرٍ وَأَبِيهِ", "Jābir and his father", "Câbir ile babası"); PR = ("النَّبِيِّ", "the Prophet", "Peygamber"); IU = ("ابْنِ أُنَيْسٍ", "Ibn Unays", "İbn Üneys")
HD = ("«حَدِيثٌ»", "the ḥadīth", "hadis"); MS = ("الرَّسُولِ", "the messenger", "haberci")
SRL = (" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «أَنَّ»", "; the clause is the predicate of أَنَّ, in the seat of raf'", "; cümle enne'nin haberi olarak mahallen merfû")
def BOTH(ts):
    """the prayer for Jābir AND his father, as the pronoun after it says («عَنْهُمَا»)"""
    ts[0]["irab"]["en"] = ts[0]["irab"]["en"].replace("pleased with him", "pleased with them both"); ts[0]["irab"]["tr"] = ts[0]["irab"]["tr"].replace("Allah ondan", "Allah ikisinden"); return ts
S1 = [
 SEN(1, "From Jābir ibn ʿAbd Allāh, may God be pleased with them both: a ḥadīth reached him from one of the Companions of the Prophet, may God bless him and grant him peace.",
     "Câbir b. Abdullah'tan (Allah ikisinden de razı olsun): Ona, Peygamber'in (sallallâhu aleyhi ve sellem) ashabından bir adamdan bir hadis ulaştı.",
 [AN("عَنْ", KHM("تَقْدِيرُهُ: يُرْوَى", "verb: «(it is told)»", "fiile: «(rivayet edilir)»")), NAME("جَابِرِ", "jabir-name", "majr", by="عَنْ", note=(" — وَحُذِفَ تَنْوِينُهُ لِوَصْفِهِ بِـ«ابْنٍ» مُضَافٍ إِلَى عَلَمٍ", " — it loses its tanwin because «son of (a name)» describes it", " — «falan oğlu» ile vasıflandığı için tenvini düşer")),
  *IBN_BN("jarr", "عَبْدِ", "abd", ("جَابِرِ", "Jābir", "Câbir"), mudaf=True), ALLAH_MI(), *BOTH(RADIYA(FA)[:2]), PRON_J("عَنْهُمَا", "an", "هُمَا", hg("رَضِيَ", "be pleased", "«radıye»ye"), ref=FA, p="،"),
  INNA_P("أَنَّهُ", "anna", enc="هُ", ref=JA, cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ نَائِبُ فَاعِلٍ لِلْفِعْلِ الْمَحْذُوفِ", "; the maṣdar it makes is the deputy doer of the verb left out", "; oluşan masdar, mahzûf fiilin nâib-i fâilidir")),
  VERB("بَلَغَهُ", "balagha", "m", enc="هُ", encref=JA, doer_after=True, cl=SRL), NOUN("حَدِيثٌ", "hadith", "fail"), AN("عَنْ", KHM("نَعْتٍ لِـ«حَدِيثٌ»", "adjective of «ḥadīth»", "«hadîs»in na'tına")), NOUN("رَجُلٍ", "rajul", "majr", by="عَنْ"),
  PREPT("مِنْ", "min", KHM("نَعْتٍ لِـ«رَجُلٍ»", "adjective of «a man»", "«racül»ün na'tına")), NOUN("أَصْحَابِ", "sahib", "majr", by="مِنْ", mudaf=True, g=["jam-taksir"]), NOUN("النَّبِيِّ", "nabi", "mi"), *SALLA(".")]),
 SEN(2, "«So I bought a camel and saddled up, and rode a month to reach him,", "«Bir deve satın aldım, yükümü bağlayıp bir ay ona doğru yol aldım;",
 [VERB("فَابْتَعْتُ", "ibtaa", "mtu", form="form-viii-verbs", g=["hollow-verbs"], pre=("fa",)), NOUN("بَعِيرًا", "bair", "maful", p="،"), VERB("فَشَدَدْتُ", "shadda", "mtu", g=["doubled-verbs"], pre=("fa",)),
  PRON_J("إِلَيْهِ", "ila", "هِ", ("بِحَالٍ مَحْذُوفَةٍ: ذَاهِبًا إِلَيْهِ", "an omitted ḥāl: «(going) to him»", "mahzûf hâle: «ona (giderek)»"), ("الرَّجُلِ", "the man", "o adam")), NOUN("رَحْلِي", "rahl", "maful", sign="ya", enc="ي", ref=JA, g=["ya-al-mutakallim"]),
  NOUN("شَهْرًا", "shahr", "zarf", "nasb", note=(" — ظَرْفُ زَمَانٍ لِمُدَّةِ السَّفَرِ", " — an adverb of time: how long he travelled", " — zaman zarfı: yolculuğun süresi"), p="،")]),
 SEN(3, "until I came to Shām — and there was ʿAbd Allāh ibn Unays!", "nihayet Şam'a vardım; bir de baktım ki o kişi Abdullah b. Üneys!",
 [HATTA_IBT(), VERB("قَدِمْتُ", "qadima", "mtu"), NAME("الشَّامَ", "sham", "maful", note=(" (عَلَى التَّوَسُّعِ، وَقِيلَ: ظَرْفُ مَكَانٍ)", " (by extension; some call it an adverb of place)", " (genişletme yoluyla; mekân zarfı diyen de vardır)"), p="،"),
  LINK(FA_IDHA(), "mubtada-khabar"), NAME("عَبْدُ", "abd", "mubt", mudaf=True, note=(" — وَالْخَبَرُ مَحْذُوفٌ تَقْدِيرُهُ: هُوَ الرَّجُلُ", " — its khabar is left out: «(is the man)»", " — haberi mahzûftur: «(o adammış)»"), g=["hadhf-wa-taqdir"]), ALLAH_MI(),
  *IBN_BN("raf", "أُنَيْسٍ", "unays", ("عَبْدُ", "ʿAbd (Allāh)", "Abdullah"), p="!")]),
 SEN(4, "I sent word to him that Jābir was at the door.", "Ona, «Câbir kapıda» diye haber gönderdim.",
 [VERB("فَبَعَثْتُ", "baatha", "mtu", pre=("fa",)), PRON_J("إِلَيْهِ", "ila", "هِ", hg("بَعَثْتُ", "sent", "«beastü»ye"), IU),
  INNA_P("أَنَّ", "anna", cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ جَرٍّ بِبَاءٍ مَحْذُوفَةٍ", "; the maṣdar it makes is in the seat of jarr after a ba left out", "; oluşan masdar, düşürülmüş bâ ile mahallen mecrûr")), NAME("جَابِرًا", "jabir-name", "isminna-anna"),
  NOUN("بِالْبَابِ", "bab", "majr", pre=("bi",), note=HG(KHM("خَبَرِ أَنَّ", "predicate of أَنَّ", "enne'nin haberine")), p=".")]),
 SEN(5, "The messenger came back and said: «Jābir ibn ʿAbd Allāh?»", "Haberci geri dönüp «Câbir b. Abdullah mı?» dedi.",
 [VERB("فَرَجَعَ", "rajaa", "m", doer_after=True, pre=("fa",)), NOUN("الرَّسُولُ", "rasul", "fail"), QALA_HID(MS, pre=("fa",)),
  NAME("جَابِرُ", "jabir-name", "khmh", note=(" — تَقْدِيرُهُ: أَأَنْتَ جَابِرٌ؟ وَحُذِفَ تَنْوِينُهُ لِوَصْفِهِ بِـ«ابْنٍ»", " — understood: «are you Jābir?»; it loses its tanwin because «son of» describes it", " — takdiri: «sen Câbir misin?»; «oğlu» ile vasıflandığı için tenvini düşer")),
  *IBN_BN("raf", "عَبْدِ", "abd", ("جَابِرُ", "Jābir", "Câbir"), mudaf=True), ALLAH_MI(p="؟")]),
 SEN(6, "I said: «Yes.» So he came out and embraced me.", "«Evet» dedim. O da çıkıp beni kucakladı.",
 [VERB("فَقُلْتُ", "qala", "mtu", g=["hollow-verbs"], pre=("fa",), cl=QALA_W, p=":"), PART("نَعَمْ", "naam", "حَرْفُ جَوَابٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ مِنَ الْإِعْرَابِ.", "نَعَمْ «yes», a particle of answer, built, with no seat.", "«Neam» cevap harfi, mebnî, mahalli yoktur.", ["al-istifham"], p="،"),
  VERB("فَخَرَجَ", "kharaja", "m", hid="هُوَ", ref=IU, pre=("fa",)), VERB("فَاعْتَنَقَنِي", "itanaqa", "m", form="form-viii-verbs", enc="نِي", encref=JA, hid="هُوَ", ref=IU, note=WIQAYA, pre=("fa",), p=".")]),
 SEN(7, "I said: «A ḥadīth has reached me which I have not heard; I feared that I might die, or you might die.»", "«Bana ulaşan, ama (senden) işitmediğim bir hadis var; ben ölürüm ya da sen ölürsün diye korktum» dedim.",
 [VERB("قُلْتُ", "qala", "mtu", g=["hollow-verbs"], cl=QALA_W, p=":"), NOUN("حَدِيثٌ", "hadith", "khmh", note=(" — تَقْدِيرُهُ: سَبَبُ مَجِيئِي حَدِيثٌ", " — understood: «(what brought me is) a ḥadīth»", " — takdiri: «(gelme sebebim) bir hadistir»")),
  VERB("بَلَغَنِي", "balagha", "m", enc="نِي", encref=JA, hid="هُوَ", ref=HD, note=WIQAYA, cl=NAAT_RAF), LAM_J(), VERB("أَسْمَعْهُ", "samia", "uj", g=["lam-jazim"], enc="هُ", encref=HD, hid="أَنَا", ref=JA, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ نَعْتٌ ثَانٍ لِـ«حَدِيثٌ»", "; the clause is a second adjective of «ḥadīth», in the seat of raf'", "; cümle «hadîs»in ikinci na'tı, mahallen merfû"), p="،"),
  VERB("خَشِيتُ", "khashiya", "mtu", g=["naqis-verbs"]), AN_M(("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«خَشِيتُ»", "in the seat of nasb, the object of «feared»", "mahallen mansûb, «haşîtü»nün mef'ûlü")), VERB("أَمُوتَ", "mata-die", "us", g=["hollow-verbs"], hid="أَنَا", ref=JA),
  PART("أَوْ", "aw", "حَرْفُ عَطْفٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "أَوْ «or» conjoins.", "«Ev» atıf harfi.", ["aw-imma-am-la-bal-lakin-fil-kafiya"], pos="conj"), VERB("تَمُوتَ", "mata-die", "usatf", g=["hollow-verbs"], hid="أَنْتَ", ref=IU, p=".")]),
]
NEW = {"unays": NP("أُنَيْس", "Unays — in «Ibn Unays»: ʿAbd Allāh ibn Unays al-Juhanī, a Companion who lived his last years in Shām", "Üneys — «İbn Üneys»: ömrünün sonunu Şam'da geçiren sahâbî Abdullah b. Üneys el-Cühenî", level=3)}
CHANGED = []
MANIFEST = manifest376(SLUG, 3, {"ar": "جَابِرٌ وَسَفَرُ شَهْرٍ", "en": "Jābir's Month on the Road", "tr": "Câbir'in Bir Aylık Yolu"},
 {"ar": "سَافَرَ شَهْرًا لِحَدِيثٍ وَاحِدٍ", "en": "A Month's Ride for One Ḥadīth", "tr": "Tek Bir Hadis İçin Bir Ay Yol"}, "adabmufrad",
 ("ص ٥٣٩–٥٤٠، الْحَدِيثُ ٩٧٠، بَابُ الْمُعَانَقَةِ؛ صَحِيحٌ (الْأَلْبَانِيُّ، «الصَّحِيحَةُ» ١٦٠)", "pp. 539–540, no. 970, the chapter on embracing; graded sound, ṣaḥīḥ (al-Albānī, «al-Ṣaḥīḥa» 160)", "s. 539–540, no. 970, kucaklaşma babı; hükmü sahih (Elbânî, «es-Sahîha» 160)"),
 ("مِنْ «عَنْ جَابِرٍ» إِلَى «أَوْ تَمُوتَ»", "from «From Jābir» to «or you might die»", "«An Câbir»den «ev temût»e kadar"),
 vow="most", changed=CHANGED,
 kept=[("«فَابْتَعْتُ»، وَفِي نُسْخَةٍ «فَابْتَاعَ» كَمَا ذَكَرَ الْمَطْبُوعُ؛ فَالْكَلَامُ يَنْتَقِلُ مِنَ الْغَيْبَةِ إِلَى التَّكَلُّمِ", "«I bought»; the print notes that another copy has «he bought» — so the report passes from «he» to «I»", "«fe'bta'tü» (satın aldım); baskı, bir nüshada «fe'btâa» (satın aldı) olduğunu bildirir; anlatım «o»dan «ben»e geçer")],
 left=("نَصُّ الْحَدِيثِ الَّذِي سَمِعَهُ جَابِرٌ، وَهُوَ بَعْدَ هَذَا الْمَوْضِعِ مُبَاشَرَةً: لَمْ نَنْقُلْهُ هُنَا وَلَمْ نَحْكِ مَعْنَاهُ بِلَفْظِنَا", "the ḥadīth Jābir came for, which follows at once: it is not given here, nor told in our own words", "Câbir'in dinlemeye geldiği hadisin metni hemen bundan sonra gelir: burada verilmedi, kendi sözlerimizle de anlatılmadı"),
 extra=SERIES(1, ("٥", "5")),
 hoca=[("«شَدَدْتُ إِلَيْهِ رَحْلِي»: the pronoun is taken as the man he rode to, not the camel", "«şedettü ileyhi rahlî»: zamir deveye değil, yanına gittiği adama döndürüldü")])
GLOSS_HERE = {"rajul": ("man", "adam"), "idha": ("(here) and there! — of surprise", "(burada) ansızın, bir de bakmış ki"), "bab": ("a door", "kapı"), "kharaja": ("to go out", "çıkmak"), "jabir-name": ("Jābir — Jābir ibn ʿAbd Allāh, a Companion of Medina", "Câbir — Medineli sahâbî Câbir b. Abdullah"), "balagha": ("to reach (someone)", "ulaşmak"), "shadda": ("to tie, to fasten", "bağlamak, sıkmak"), "rahl": ("saddle and baggage of a camel", "deve semeri, yol eşyası"),
 "rasul": ("a messenger, one sent with word", "haberci, gönderilen kişi"), "sahib": ("a companion; أَصْحَاب: the Companions", "arkadaş; أَصْحَاب: ashâb, sahâbîler"), "rajaa": ("to come back", "geri dönmek"), "baatha": ("to send, to send word", "göndermek, haber göndermek"), "khashiya": ("to fear", "korkmak"),
 "hadith": ("ḥadīth", "hadis"), "nabi": ("prophet; النَّبِيّ: the Prophet", "peygamber"), "shahr": ("month", "ay"), "sham": ("Shām, greater Syria", "Şam: bugünkü Suriye ve çevresi"), "qala": ("to say", "demek"), "qadima": ("to arrive, to come to", "varmak, gelmek")}
if __name__ == "__main__":
    finish(SLUG, TITLES, [S1], NEW, MANIFEST, GLOSS_HERE, CHANGED=CHANGED)
