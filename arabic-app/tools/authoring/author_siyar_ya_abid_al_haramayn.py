"""Author content/samples/siyar-ya-abid-al-haramayn — «يَا عَابِدَ الْحَرَمَيْنِ», on the shelf «الْأَخْبَار وَالتَّرَاجِم» (v372-STO; the v371-A kit).

RECEIVED TEXT, VERBATIM: al-Dhahabī, Siyar aʿlām al-nubalāʾ (the Risāla edition as Shamela 10906 carries it), the entry on ʿAbd Allāh ibn
al-Mubārak (no. 112), vol. 8 pp. 412–413: ONE contiguous run — the report of Muḥammad ibn Ibrāhīm ibn Abī Sukayna, the seven verses Ibn al-Mubārak
dictated to him at Ṭarsūs for al-Fuḍayl ibn ʿIyāḍ, and al-Fuḍayl's answer, «وَرَوَى: عَبْدُ اللهِ بنُ مُحَمَّدٍ» … «صَدَقَ أَبُو عَبْدِ الرَّحْمَنِ وَنَصَحَ».
Imported verbatim in v371-I. The print's vowels are kept (siyar_layers; its kasra in «الحَرَمِيْنِ» stays as printed and is put to the hoca); its
footnote marks «(١)» «(٢)» are dropped. One bayt = one sentence, the hemistich break riding as «•» (the house's verse mark, tabaqat-sakrat-al-mawt).
The witness reads «الفضل بن عياض» for the first «الفُضَيْلِ»: witness_diff records it, the Risāla text is kept. The verses' allusions to a ḥadīth
and to Āl ʿImrān 3:169 are marked with the manifest's references (QH).
Run: python3 tools/authoring/author_siyar_ya_abid_al_haramayn.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from imports371_common import *

SLUG = "siyar-ya-abid-al-haramayn"
QHD, QQA = QH(SLUG, 0), QH(SLUG, 1)
IM = ("ابْنِ الْمُبَارَكِ", "Ibn al-Mubārak", "İbnü'l-Mübârek")
FD = ("الْفُضَيْلِ", "al-Fuḍayl", "Fudayl")
MI = ("مُحَمَّدِ بْنِ إِبْرَاهِيمَ", "Muḥammad ibn Ibrāhīm", "Muhammed b. İbrâhim")
WE = ("الْمُجَاهِدِينَ", "us (the fighters)", "biz (mücahitler)")
HDN = H("بِـ«حَدَّثَنَا»", "«told us»", "«haddesenâ»ya")
VERSE = (" — وَهُوَ آخِرُ الشَّطْرِ الْأَوَّلِ", " — the end of the first hemistich", " — ilk mısraın sonu")
def NOTE_Q(t, q):
    t["irab"]["ar"] = t["irab"]["ar"].rstrip(".") + q[0][0] + "."
    t["irab"]["en"] = t["irab"]["en"].rstrip(".") + q[0][1] + "."
    t["irab"]["tr"] = t["irab"]["tr"].rstrip(".") + q[0][2] + "."
    return t
YUKDHABU = lambda cl, p=None: VERB("يُكْذَبُ", "kadhaba", "u", hid="هُوَ", ref=("الْقَوْلِ", "the saying", "söz"),
    note=(" — مَبْنِيٌّ لِلْمَجْهُولِ، وَنَائِبُ الْفَاعِلِ ضَمِيرٌ مُسْتَتِرٌ", " — in the passive: «is (not) belied»; its deputy doer the hidden «it»", " — meçhul: «yalanlanmaz»; nâib-i fâili gizli zamir"), cl=cl, p=p)
TITLES = [{"ar": "يَا عَابِدَ الْحَرَمَيْنِ", "en": "O worshipper of the two Sanctuaries", "tr": "Ey iki Harem'in âbidi"}]
S1 = [
 SEN(1, "ʿAbd Allāh ibn Muḥammad, the qāḍī of Naṣībīn, related: Muḥammad ibn Ibrāhīm ibn Abī Sukayna told us; he said:",
     "Nusaybin kadısı Abdullah b. Muhammed rivayet etti: Bize Muhammed b. İbrâhim b. Ebî Süküyne anlattı; dedi ki:",
 [VERB("وَرَوَى", "rawa", "ma", g=["naqis-verbs"], doer_after=True, pre=("wa-isti",), note=(" — وَالْقَائِلُ الذَّهَبِيُّ", " — al-Dhahabī speaking", " — söyleyen Zehebî"), p=":"),
  NOUN("عَبْدُ", "abd", "fail", mudaf=True), ALLAH_MI(), BN("raf", ("عَبْدُ اللهِ", "ʿAbd Allāh", "Abdullah")), NAME("مُحَمَّدٍ", "muhammad", "mi"),
  NOUN("قَاضِي", "qadi", "naat", "raf", mudaf=True, of=("عَبْدُ اللهِ", "ʿAbd Allāh", "Abdullah"), note=(" — بِالضَّمَّةِ الْمُقَدَّرَةِ عَلَى الْيَاءِ لِلثِّقَلِ، ثَبَتَتْ يَاؤُهُ بِالْإِضَافَةِ", " — the ḍamma estimated on the ya, which stays because it is annexed", " — damme yâ üzerinde takdîrî; izâfetle yâsı kalır")),
  NAME("نَصِيبِينَ", "nasibin", "mi", dipt="tanith", note=(" — مَدِينَةٌ بِالْجَزِيرَةِ، عَلَى ضَبْطِ الطَّبْعَةِ بِفَتْحِ النُّونِ؛ وَتُعْرَبُ أَيْضًا إِعْرَابَ الْمُلْحَقِ بِجَمْعِ الْمُذَكَّرِ السَّالِمِ: مَجْرُورٌ بِالْيَاءِ، وَاللَّفْظُ وَاحِدٌ", " — a town of al-Jazīra, as the print vowels it (fatḥa on the nūn); it is also declined like the sound masculine plural, in jarr by the ya — the same written form", " — Cezîre'de bir şehir, baskının harekelediği gibi (nûn fethalı); cem-i müzekker sâlime mülhak olarak yâ ile mecrûr da okunur — yazılışı aynıdır"), p="،"),
  ISNAD_HADDATHANA(), NAME("مُحَمَّدُ", "muhammad", "fail", note=NT), BN("raf", ("مُحَمَّدُ", "Muḥammad", "Muhammed")),
  NAME("إِبْرَاهِيمَ", "ibrahim", "mi", dipt="ujma"), BN("jarr", ("إِبْرَاهِيمَ", "Ibrāhīm", "İbrâhim")), NOUN("أَبِي", "ab", "mi", sign="5", mudaf=True), NAME("سُكَيْنَةَ", "sukayna", "mi", dipt="tanith", p="،"),
  QALA_HID(MI)]),
 SEN(2, "Ibn al-Mubārak dictated to me in the year 177, and sent it with me from Ṭarsūs to al-Fuḍayl ibn ʿIyāḍ:", "İbnü'l-Mübârek 177 yılında bana yazdırdı ve onu benimle Tarsus'tan Fudayl b. İyâz'a gönderdi:",
 [VERB("أَمْلَى", "amla", "ma", form="form-iv-verbs", g=["naqis-verbs"], doer_after=True, cl=(" — وَالْجُمْلَةُ مَقُولُ الْقَوْلِ", "; the clause is what is said", "; cümle mekūlü'l-kavl")),
  PRON_J("عَلَيَّ", "ala", "يَّ", H("بِـ«أَمْلَى»", "«dictated»", "«emlâ»ya"), ref=MI),
  NOUN("ابْنُ", "ibn", "fail", mudaf=True), NAME("الْمُبَارَكِ", "mubarak-name", "mi"),
  NOUN("سَنَةَ", "sana", "zarf", mudaf=True, note=(" — ظَرْفُ زَمَانٍ مُتَعَلِّقٌ بِـ«أَمْلَى»", " — an adverb of time hanging on «dictated»", " — «emlâ»ya müteallik zaman zarfı")),
  NOUN("سَبْعٍ", "sab-seven", "mi", g=["asma-al-adad-fil-kafiya"]),
  NOUN("وَسَبْعِينَ", "sabun", "atf", "jarr", pre=("wa",), sign="bn", of=("سَبْعٍ", "seven", "yedi"), g=["asma-al-adad-fil-kafiya"]),
  NOUN("وَمِائَةٍ", "mia", "atf", "jarr", pre=("wa",), of=("سَبْعٍ", "seven", "yedi"), g=["asma-al-adad-fil-kafiya"], note=(" — وَالْأَلِفُ فِيهَا تُكْتَبُ وَلَا تُقْرَأُ", " — its alif is written, not read", " — elifi yazılır okunmaz"), p="،"),
  VERB("وَأَنْفَذَهَا", "anfadha", "m", form="form-iv-verbs", hid="هُوَ", ref=IM, enc="هَا", encref=("الْأَبْيَاتِ", "the verses", "beyitler"), pre=("wa",), note=(" — أَنْفَذَهُ: أَرْسَلَهُ", " — «sent it»", " — «gönderdi»")),
  NOUN("مَعِي", "maa", "zarf", sign="ya", enc="ي", ref=MI, note=(" — ظَرْفٌ مُتَعَلِّقٌ بِـ«أَنْفَذَ»", " — an adverb hanging on «sent»", " — «enfeze»ye müteallik zarf")),
  PREPT("إِلَى", "ila", H("بِـ«أَنْفَذَ»", "«sent»", "«enfeze»ye")), NAME("الْفُضَيْلِ", "fudayl-ibn-iyad", "majr", by="إِلَى"), BN("jarr", FD), NAME("عِيَاضٍ", "iyad", "mi"),
  PREPT("مِنْ", "min", H("بِـ«أَنْفَذَ»", "«sent»", "«enfeze»ye")), NAME("طَرَسُوسَ", "tarasus", "majr", by="مِنْ", dipt="ujma", p=":")]),
 SEN(3, "O worshipper of the two Sanctuaries, if you could see us, you would know that in your worship you are only playing.", "Ey iki Harem'in âbidi, bizi görseydin, ibadette oyun oynadığını bilirdin.",
 [YA(), NOUN("عَابِدَ", "abid", "munada", mudaf=True, g=["ism-fail"], note=(" — مُنَادًى مُضَافٌ مَنْصُوبٌ", " — a vocative annexed, in nasb", " — muzâf münâdâ, mansûb")),
  NOUN("الْحَرَمِينِ", "haram-sanctuary", "mi", sign="du", note=(" — مُثَنَّى «الْحَرَم»: مَكَّةُ وَالْمَدِينَةُ؛ وَالْكَسْرَةُ عَلَى الْمِيمِ كَمَا فِي الطَّبْعَةِ، وَحَقُّ الْمُثَنَّى الْفَتْحُ: الْحَرَمَيْنِ", " — the dual of al-ḥaram: Mecca and Madina; the kasra on the mīm is the print's — the dual wants a fatḥa (al-ḥaramayn)", " — «el-harem»in tesniyesi: Mekke ve Medine; mîmdeki kesre baskınındır — tesniye fetha ister")),
  PART("لَوْ", "law", "حَرْفُ شَرْطٍ غَيْرُ جَازِمٍ لِامْتِنَاعِ الْجَوَابِ لِامْتِنَاعِ الشَّرْطِ — وَالْجُمْلَةُ الشَّرْطِيَّةُ مُسْتَأْنَفَةٌ.", "لَوْ «if», a particle of condition that does not govern jazm.", "«Lev» cezmetmeyen şart harfi.", ["huruf-al-shart-fil-kafiya"]),
  VERB("أَبْصَرْتَنَا", "absara", "mta", form="form-iv-verbs", enc="نَا", encref=WE, p="•"),
  tok("لَعَلِمْتَ", "alima", "verb", ["thulathi-mujarrad-babs", "huruf-al-shart-fil-kafiya", "zanna-wa-akhawatuha"],
      "اللَّامُ وَاقِعَةٌ فِي جَوَابِ «لَوْ»، وَعَلِمْتَ فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِتَاءِ الْفَاعِلِ، وَالتَّاءُ فَاعِلٌ — وَالْجُمْلَةُ جَوَابُ «لَوْ» لَا مَحَلَّ لَهَا.",
      "The lam stands in the answer of law; a past verb built on sukūn because the doer's ta («you») is attached — the clause answers law, with no seat.",
      "Lâm «lev»in cevabındadır; fâil tâsı bitiştiği için sükûn üzere mebnî mâzî, tâ fâil — cümle «lev»in cevabı, mahalli yoktur.",
      segments=[seg("لَ", "la-jawab-law", "part"), seg("عَلِمْ", "alima", "verb"), seg("تَ", "pron-2ms", "pron")]),
  PART("أَنَّكَ", "anna", "أَنَّ حَرْفُ تَوْكِيدٍ وَنَصْبٍ، وَالْكَافُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ اسْمُهَا — وَالْمَصْدَرُ الْمُؤَوَّلُ سَدَّ مَسَدَّ مَفْعُولَيْ «عَلِمْتَ».", "أَنَّ «that», with «you» its noun in the seat of nasb — the maṣdar stands in for both objects of «know».",
       "«Enne»; kâf ismi — te'vîlî masdar «alimte»nin iki mef'ûlünün yerini tutar.", ["inna-wa-akhawatuha", "zanna-wa-akhawatuha"], enc="كَ"),
  PREPT("فِي", "fi", H("بِـ«تَلْعَبُ»", "«playing»", "«tel'abu»ya")), NOUN("الْعِبَادَةِ", "ibada", "majr", by="فِي", g=["masdar"]),
  VERB("تَلْعَبُ", "laiba", "u", hid="أَنْتَ", ref=FD, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «أَنَّ»", "; the clause is the predicate of anna", "; cümle enne'nin haberi"), p=".")]),
 SEN(4, "Whoever dyes his neck with his tears — our throats are dyed with our blood.", "Kim boynunu gözyaşlarıyla boyarsa, bizim gerdanlarımız kanlarımızla boyanır.",
 [PART("مَنْ", "man", "اسْمُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، وَخَبَرُهُ جُمْلَةُ الشَّرْطِ وَالْجَوَابِ.", "A noun of condition «whoever», built, in the seat of raf' as the mubtadaʾ; condition and answer are its khabar.",
       "Şart ismi «men», mebnî, mahallen merfû mübtedâ; haberi şart ve cevap cümlesi.", ["huruf-al-shart-fil-kafiya", "mubtada-khabar"], pos="pron"),
  VERB("كَانَ", "kana", "m", form="kana-wa-akhawatuha", g=["hollow-verbs"], hid="هُوَ", ref=("مَنْ", "«whoever»", "«men»"), note=(" — نَاقِصٌ، فِعْلُ الشَّرْطِ فِي مَحَلِّ جَزْمٍ", " — defective; the condition, in the seat of jazm", " — nâkıs; şart fiili, mahallen meczûm")),
  VERB("يَخْضِبُ", "khadaba-ant", "u", hid="هُوَ", ref=("مَنْ", "«whoever»", "«men»"), cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرُ «كَانَ»", "; the clause is kāna's predicate", "; cümle kâne'nin haberi")),
  NOUN("جِيدَهُ", "jid", "maful", enc="هُ", ref=("مَنْ", "«whoever»", "«men»")),
  NOUN("بِدُمُوعِهِ", "dam-tear", "majr", pre=("bi",), enc="هِ", ref=("مَنْ", "«whoever»", "«men»"), note=(" — جَمْعُ دَمْعٍ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«يَخْضِبُ»", " — the plural of damʿ; the phrase hangs on «dyes»", " — «dem'»in çoğulu; câr-mecrûr «yahdibu»ya müteallik"), p="•"),
  NOUN("فَنُحُورُنَا", "nahr-chest", "mubt", pre=("fa",), enc="نَا", ref=WE, note=(" — وَالْفَاءُ رَابِطَةٌ لِجَوَابِ الشَّرْطِ، وَالْجُمْلَةُ فِي مَحَلِّ جَزْمٍ جَوَابُهُ؛ جَمْعُ نَحْرٍ", " — the fa links the answer of the condition, the clause its answer in the seat of jazm; the plural of naḥr", " — fâ şartın cevabını bağlar; cümle mahallen meczûm cevap; «nahr»ın çoğulu")),
  NOUN("بِدِمَائِنَا", "dam-blood", "majr", pre=("bi",), enc="نَا", ref=WE, note=(" — جَمْعُ دَمٍ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«تَتَخَضَّبُ»", " — the plural of dam; the phrase hangs on «are dyed»", " — «dem»in çoğulu; câr-mecrûr «tetehaddabu»ya müteallik")),
  VERB("تَتَخَضَّبُ", "takhaddaba", "u", form="form-v-verbs", hid="هِيَ", ref=("النُّحُورِ", "the throats", "gerdanlar"), cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «نُحُورُنَا»", "; the clause is the khabar of «our throats»", "; cümle «nuhûrunâ»nın haberi"), p=".")]),
 SEN(5, "Or whoever tires his horses in vain — our horses tire on the day of the morning raid.", "Ya da kim atlarını boş yere yorarsa, bizim atlarımız baskın sabahında yorulur.",
 [PART("أَوْ", "aw", "حَرْفُ عَطْفٍ مَبْنِيٌّ عَلَى السُّكُونِ — عَطَفَ «كَانَ» عَلَى «كَانَ» فِعْلِ الشَّرْطِ قَبْلَهُ.", "أَوْ «or» — it conjoins this «was» to the «was» of the condition before it.", "«Ev» atıf harfi — bu «kâne»yi önceki şart fiili «kâne»ye atfeder.", ["atf-nasaq"]),
  VERB("كَانَ", "kana", "m", form="kana-wa-akhawatuha", g=["hollow-verbs"], hid="هُوَ", ref=("مَنْ", "«whoever»", "«men»"), note=(" — نَاقِصٌ، مَعْطُوفٌ عَلَى فِعْلِ الشَّرْطِ", " — defective, conjoined to the verb of the condition", " — nâkıs, şart fiiline ma'tûf")),
  VERB("يُتْعِبُ", "ataba-tire", "u", form="form-iv-verbs", hid="هُوَ", ref=("مَنْ", "«whoever»", "«men»"), cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرُ «كَانَ»", "; the clause is kāna's predicate", "; cümle kâne'nin haberi")),
  NOUN("خَيْلَهُ", "khayl", "maful", enc="هُ", ref=("مَنْ", "«whoever»", "«men»")),
  PREPT("فِي", "fi", H("بِـ«يُتْعِبُ»", "«tires»", "«yut'ibu»ya")), NOUN("بَاطِلٍ", "batil", "majr", by="فِي", p="•"),
  NOUN("فَخُيُولُنَا", "khayl", "mubt", pre=("fa",), enc="نَا", ref=WE, note=(" — وَالْفَاءُ رَابِطَةٌ لِلْجَوَابِ؛ جَمْعُ خَيْلٍ", " — the fa links the answer; the plural of khayl", " — fâ cevabı bağlar; «hayl»in çoğulu")),
  NOUN("يَوْمَ", "yawm", "zarf", mudaf=True, note=(" — ظَرْفُ زَمَانٍ مُتَعَلِّقٌ بِـ«تَتْعَبُ»", " — an adverb of time hanging on «tire»", " — «tet'abu»ya müteallik zaman zarfı")), NOUN("الصَّبِيحَةِ", "sabiha-raid", "mi"),
  VERB("تَتْعَبُ", "taiba", "u", hid="هِيَ", ref=("الْخُيُولِ", "the horses", "atlar"), cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «خُيُولُنَا»", "; the clause is the khabar of «our horses»", "; cümle «huyûlunâ»nın haberi"), p=".")]),
 SEN(6, "The scent of ambergris is yours, and our ambergris is the dust of the hooves, the sweeter dust.", "Amber kokusu sizin; bizim amberimiz ise toynakların tozu, o daha güzel kokulu toz.",
 [NOUN("رِيحُ", "rih", "mubt", mudaf=True), NOUN("الْعَبِيرِ", "abir-perfume", "mi"),
  PRON_J("لَكُمْ", "li", "كُمْ", H("بِمَحْذُوفٍ خَبَرٍ", "an omitted khabar", "mahzûf habere"), ref=("الْعُبَّادِ", "you (the worshippers)", "siz (âbidler)")),
  PART("وَنَحْنُ", "nahnu", "الْوَاوُ عَاطِفَةٌ، وَنَحْنُ ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ.", "The waw conjoins; «we», a detached pronoun, built on ḍamma, in the seat of raf' as the mubtadaʾ.",
       "Vâv atıf; «nahnu» munfasıl zamir, damme üzere mebnî, mahallen merfû mübtedâ.", ["mubtada-khabar"], pre=("wa",), pos="pron"),
  NOUN("عَبِيرُنَا", "abir-perfume", "mubt", enc="نَا", ref=WE, note=(" — مُبْتَدَأٌ ثَانٍ، وَالْجُمْلَةُ «عَبِيرُنَا رَهَجُ …» فِي مَحَلِّ رَفْعٍ خَبَرُ «نَحْنُ»", " — a second mubtadaʾ; the clause «our ambergris is the dust …» is the khabar of «we»", " — ikinci mübtedâ; «abîrunâ rehecu …» cümlesi «nahnu»nun haberi"), p="•"),
  NOUN("رَهَجُ", "rahaj", "khabar", mudaf=True), NOUN("السَّنَابِكِ", "sunbuk", "mi", note=(" — جَمْعُ سُنْبُكٍ: طَرَفُ الْحَافِرِ", " — the plural of sunbuk, the tip of a hoof", " — «sünbük»ün çoğulu: toynak ucu")),
  NOUN("وَالْغُبَارُ", "ghubar", "atf", "raf", pre=("wa",), of=("رَهَجُ", "the dust", "toz")),
  NOUN("الْأَطْيَبُ", "atyab", "naat", "raf", of=("الْغُبَارُ", "the dust", "toz"), g=["ism-al-tafdil-fil-kafiya"], p=".")]),
 SEN(7, "There has come to us, from what our Prophet said, a sound and truthful saying that is not belied:", "Peygamberimizin sözünden bize doğru, sahih, yalanlanmayan bir söz geldi:",
 [tok("وَلَقَدْ", "qad", "part", ["qad-harf", "huruf-al-qasam-fil-kafiya"], "الْوَاوُ اسْتِئْنَافِيَّةٌ، وَاللَّامُ وَاقِعَةٌ فِي جَوَابِ قَسَمٍ مُقَدَّرٍ، وَقَدْ حَرْفُ تَحْقِيقٍ.",
      "The waw resumes; the lam answers an understood oath; قَدْ the particle of assurance.", "Vâv isti'nâf; lâm takdîrî kasemin cevabındadır; «kad» tahkîk harfi.",
      segments=[seg("وَ", "wa", "conj"), seg("لَ", "lam-qasam", "part"), seg("قَدْ", "qad", "part")]),
  VERB("أَتَانَا", "ata", "ma", g=["naqis-verbs", "mahmuz-verbs"], enc="نَا", encref=WE, doer_after=True),
  PREPT("مِنْ", "min", H("بِـ«أَتَى»", "«came»", "«etâ»ya")), NOUN("مَقَالِ", "maqal", "majr", by="مِنْ", mudaf=True), NOUN("نَبِيِّنَا", "nabi", "mi", enc="نَا", ref=WE, p="•"),
  NOUN("قَوْلٌ", "qawl", "fail"), NOUN("صَحِيحٌ", "sahih", "naat", "raf", of=("قَوْلٌ", "a saying", "söz")), NOUN("صَادِقٌ", "sadiq", "naat", "raf", of=("قَوْلٌ", "a saying", "söz"), note=(" — نَعْتٌ ثَانٍ", " — a second adjective", " — ikinci na't")),
  LA_NAFIYA(), YUKDHABU((" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ نَعْتٌ ثَالِثٌ لِـ«قَوْلٌ»", "; the clause is a third description of «a saying»", "; cümle «kavlun»un üçüncü na'tı"), p=":")]),
 SEN(8, "The dust of God's horses in a man's nostrils and the smoke of a blazing fire are not alike.", "Allah yolundaki atların bir kişinin burnundaki tozu ile alevlenen ateşin dumanı bir olmaz.",
 [NOTE_Q(PART("لَا", "la-nafiya", "حَرْفُ نَفْيٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا عَمَلَ لَهُ — وَالْبَيْتُ بَيَانٌ لِلْقَوْلِ قَبْلَهُ.", "لَا negates and governs nothing — the verse spells out the saying before it.", "«Lâ» nefy harfi, amel etmez — beyit önceki sözü açıklar.", ["la-nafiya"]), QHD),
  VERB("يَسْتَوِي", "istawa", "uy", form="form-viii-verbs", g=["naqis-verbs"], doer_after=True),
  NOUN("وَغُبَارُ", "ghubar", "fail", pre=("wa",), mudaf=True, note=(" — وَالْوَاوُ زَائِدَةٌ لِإِقَامَةِ الْوَزْنِ", " — the waw is extra, for the metre", " — vâv vezin için zâiddir")),
  NOUN("خَيْلِ", "khayl", "mi", mudaf=True), ALLAH_MI(),
  PREPT("فِي", "fi", H("بِمَحْذُوفٍ حَالٍ مِنْ «غُبَارُ»", "an omitted ḥāl of «the dust»", "«ğubâru»dan mahzûf hâle")), NOUN("أَنْفِ", "anf", "majr", by="فِي", mudaf=True, p="•"),
  NOUN("امْرِئٍ", "imru", "mi", note=(" — وَعَيْنُهُ تَتْبَعُ آخِرَهُ فِي الْحَرَكَةِ", " — its middle letter follows its last in vowel", " — orta harfi harekede sonuncusuna uyar")),
  NOUN("وَدُخَانُ", "dukhan", "atf", "raf", pre=("wa",), mudaf=True, of=("غُبَارُ", "the dust", "toz")), NOUN("نَارٍ", "nar", "mi"),
  VERB("تَلْهَبُ", "lahiba", "u", hid="هِيَ", ref=("النَّارِ", "the fire", "ateş"), cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ نَعْتٌ لِـ«نَارٍ»", "; the clause describes «a fire», in the seat of jarr", "; cümle «nârin»ın na'tı, mahallen mecrûr"), p=".")]),
 SEN(9, "This is God's Book, speaking among us: the martyr is not dead — it is not belied.", "Bu, aramızda konuşan Allah'ın Kitabı: Şehit ölü değildir — bu yalanlanmaz.",
 [HADHA("فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ", "in the seat of raf' as the mubtadaʾ", "mahallen merfû mübtedâ"), NOUN("كِتَابُ", "kitab", "khabar", mudaf=True), ALLAH_MI(),
  VERB("يَنْطِقُ", "nataqa", "u", hid="هُوَ", ref=("الْكِتَابِ", "the Book", "Kitap"), cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ مِنْ «كِتَابُ اللهِ»", "; the clause is a ḥāl of «God's Book»", "; cümle «kitâbu'llâh»tan hâl")),
  NOUN("بَيْنَنَا", "bayna", "zarf", enc="نَا", ref=WE, note=(" — ظَرْفُ مَكَانٍ مُتَعَلِّقٌ بِـ«يَنْطِقُ»", " — an adverb of place hanging on «speaking»", " — «yentıku»ya müteallik mekân zarfı"), p="•"),
  NOTE_Q(tok("لَيْسَ", "laysa", "verb", ["kana-wa-akhawatuha"], "فِعْلٌ مَاضٍ نَاقِصٌ جَامِدٌ مَبْنِيٌّ عَلَى الْفَتْحِ — وَالْجُمْلَةُ بَيَانٌ لِمَا يَنْطِقُ بِهِ الْكِتَابُ.", "«is not», a defective, frozen past verb built on fatḥa — the clause spells out what the Book says.",
             "«Leyse» nâkıs, câmid mâzî, fetha üzere mebnî — cümle Kitab'ın söylediğini açıklar."), QQA),
  NOUN("الشَّهِيدُ", "shahid-martyr", "ismk"),
  NOUN("بِمَيِّتٍ", "mayyit", "khk", "jarr", pre=("bi",), note=(" — مَجْرُورٌ لَفْظًا بِالْبَاءِ الزَّائِدَةِ، مَنْصُوبٌ مَحَلًّا", " — in jarr in its wording after the extra ba, in nasb in its seat", " — lafzen zâid bâ ile mecrûr, mahallen mansûb")),
  LA_NAFIYA(), YUKDHABU((" — وَالْجُمْلَةُ مُسْتَأْنَفَةٌ، أَوْ فِي مَحَلِّ رَفْعٍ نَعْتٌ لِـ«كِتَابُ»", "; the clause stands alone, or describes «Book»", "; cümle isti'nâfiyye, ya da «kitâbu»nun na'tı"), p=".")]),
 SEN(10, "I met al-Fuḍayl with his letter in the Sanctuary; he read it and wept, then said: Abū ʿAbd al-Raḥmān has spoken the truth and given good counsel.",
     "Fudayl ile Harem'de, mektubuyla karşılaştım; onu okudu, ağladı, sonra dedi ki: Ebû Abdurrahman doğru söylemiş ve öğüt vermiş.",
 [VERB("فَلَقِيتُ", "laqiya", "mtu", g=["naqis-verbs"], pre=("fa",), note=(" — وَالْقَائِلُ مُحَمَّدُ بْنُ إِبْرَاهِيمَ", " — Muḥammad ibn Ibrāhīm speaking", " — söyleyen Muhammed b. İbrâhim")),
  NAME("الْفُضَيْلَ", "fudayl-ibn-iyad", "maful"),
  NOUN("بِكِتَابِهِ", "kitab", "majr", pre=("bi",), enc="هِ", ref=IM, note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ حَالٍ مِنَ التَّاءِ: وَمَعِي كِتَابُهُ", " — the phrase hangs on an omitted ḥāl of «I» («with his letter»)", " — câr-mecrûr «tu»dan mahzûf hâle müteallik («mektubuyla»)")),
  PREPT("فِي", "fi", H("بِـ«لَقِيتُ»", "«met»", "«lakītu»ya")), NOUN("الْحَرَمِ", "haram-sanctuary", "majr", by="فِي", p="،"),
  VERB("فَقَرَأَهُ", "qaraa", "m", g=["mahmuz-verbs"], hid="هُوَ", ref=FD, enc="هُ", encref=("الْكِتَابِ", "the letter", "mektup"), pre=("fa",), p="،"),
  VERB("وَبَكَى", "baka", "ma", g=["naqis-verbs"], hid="هُوَ", ref=FD, pre=("wa",), p="،"),
  PART("ثُمَّ", "thumma", "حَرْفُ عَطْفٍ لِلتَّرْتِيبِ وَالتَّرَاخِي مَبْنِيٌّ عَلَى الْفَتْحِ.", "ثُمَّ «then», a conjunction of order with an interval.", "«Sümme» tertip ve terâhî için atıf harfi.", ["atf-nasaq"]),
  QALA_HID(FD),
  VERB("صَدَقَ", "sadaqa-be-true", "m", doer_after=True), NOUN("أَبُو", "ab", "fail", sign="5", mudaf=True), NOUN("عَبْدِ", "abd", "mi", mudaf=True),
  NAME("الرَّحْمٰنِ", "rahman", "mi", note=(" — وَأَبُو عَبْدِ الرَّحْمٰنِ كُنْيَةُ ابْنِ الْمُبَارَكِ", " — Abū ʿAbd al-Raḥmān is Ibn al-Mubārak's kunya", " — Ebû Abdurrahman, İbnü'l-Mübârek'in künyesidir")),
  VERB("وَنَصَحَ", "nasaha", "m", hid="هُوَ", ref=IM, pre=("wa",), p=".")]),
]
CHAPS = [S1]
NEW_GLOSS = {
 "nasibin": NP("نَصِيبِين", "Naṣībīn — a town of al-Jazīra in Upper Mesopotamia", "Nusaybin — Yukarı Mezopotamya'da, Cezîre'de bir şehir", level=5),
 "sukayna": NP("سُكَيْنَة", "Sukayna — in the name Muḥammad ibn Ibrāhīm ibn Abī Sukayna", "Süküyne — Muhammed b. İbrâhim b. Ebî Süküyne adında", level=5),
 "anfadha": NV("أَنْفَذَ", "ن ف ذ", "IV", "to send, to dispatch (a letter, a messenger)", "göndermek, yollamak (mektup, elçi)", level=5),
 "fudayl-ibn-iyad": NP("الْفُضَيْل", "al-Fuḍayl — al-Fuḍayl ibn ʿIyāḍ, the ascetic of Mecca (d. 187 AH)", "Fudayl — Mekkeli zâhid Fudayl b. İyâz (ö. 187)", level=4),
 "haram-sanctuary": NN("حَرَم", "ح ر م", "the Sanctuary (of Mecca; الْحَرَمَانِ: Mecca and Madina)", "Harem (Mekke'deki; «el-Haremân»: Mekke ve Medine)", level=3),
 "takhaddaba": NV("تَخَضَّبَ", "خ ض ب", "V", "to be dyed, to be stained", "boyanmak, kana bulanmak", level=6),
 "ataba-tire": NV("أَتْعَبَ", "ت ع ب", "IV", "to tire, to weary (someone)", "yormak", level=4),
 "taiba": NV("تَعِبَ", "ت ع ب", "I", "to be tired, to grow weary", "yorulmak", level=3),
 "sabiha-raid": NN("صَبِيحَة", "ص ب ح", "the morning; يَوْمُ الصَّبِيحَةِ: the day of the dawn raid", "sabah; «yevmü's-sabîha»: sabah baskını günü", level=5),
 "abir-perfume": NN("عَبِير", "ع ب ر", "ambergris, a mixed perfume", "amber, karışık güzel koku", level=5),
 "rahaj": NN("رَهَج", "ر ه ج", "dust raised (by hooves in battle)", "(savaşta toynakların) kaldırdığı toz", level=6),
 "lahiba": NV("لَهِبَ", "ل ه ب", "I", "to blaze, to flame (of fire)", "alevlenmek, tutuşmak (ateş)", level=5),
}
V_NEW = {
 "anfadha": SG.derived(SG.B4, SG.W4, "ُ", "أَنْفَذ", "نْفِذ", "أَنْفِذ", "إِنْفَاذ", "مُنْفِذ", "مُنْفَذ", "أُنْفِذَ", "يُنْفَذُ", "أَنْفَذَهُ: أَرْسَلَهُ وَأَمْضَاهُ."),
 "takhaddaba": SG.derived(SG.B5, SG.W5, "َ", "تَخَضَّب", "تَخَضَّب", "تَخَضَّب", "تَخَضُّب", "مُتَخَضِّب", None, None, None, "لَازِمٌ: تَخَضَّبَ بِالدَّمِ."),
 "ataba-tire": SG.derived(SG.B4, SG.W4, "ُ", "أَتْعَب", "تْعِب", "أَتْعِب", "إِتْعَاب", "مُتْعِب", "مُتْعَب", "أُتْعِبَ", "يُتْعَبُ", "مُتَعَدٍّ: أَتْعَبَهُ: أَوْقَعَهُ فِي التَّعَبِ."),
 "taiba": SG.sound1("samia", "تَعِب", "تْعَب", "اِتْعَب", "تَعَب", "تَعِب", None, None, None, "لَازِمٌ: تَعِبَ يَتْعَبُ تَعَبًا.", cls=""),
 "lahiba": SG.sound1("samia", "لَهِب", "لْهَب", "اِلْهَب", "لَهَب", "لَاهِب", None, None, None, "لَازِمٌ: لَهِبَتِ النَّارُ تَلْهَبُ لَهَبًا: اتَّقَدَتْ."),
}
GLOSS_HERE = {"muhammad": ("Muḥammad — here ʿAbd Allāh ibn Muḥammad's father, and Muḥammad ibn Ibrāhīm ibn Abī Sukayna", "Muhammed — burada Abdullah b. Muhammed'in babası ve Muhammed b. İbrâhim b. Ebî Süküyne"),
              "ibrahim": ("Ibrāhīm — here the father of Muḥammad ibn Ibrāhīm ibn Abī Sukayna", "İbrâhim — burada Muhammed b. İbrâhim b. Ebî Süküyne'nin babası"),
              "qadi": ("a judge, a qāḍī (قَاضِي نَصِيبِينَ: the qāḍī of Naṣībīn)", "kadı («kādî Nusaybîn»: Nusaybin kadısı)"),
              "iyad": ("ʿIyāḍ — here the father of al-Fuḍayl ibn ʿIyāḍ", "İyâz — burada Fudayl b. İyâz'ın babası"),
              "abid": ("a worshipper, a devotee (عَابِدُ الْحَرَمَيْنِ: the devotee of the two Sanctuaries)", "âbid, ibadete düşkün («âbidü'l-haremeyn»)"),
              "khadaba-ant": ("to dye, to stain (with tears or blood)", "boyamak (gözyaşı ya da kanla)"),
              "khayl": ("horses; pl. خُيُول", "atlar; çoğulu «huyûl»"),
              "nahr-chest": ("the top of the breast, the throat (pl. نُحُور)", "gerdan, göğsün üstü (çoğulu «nuhûr»)"),
              "dam-blood": ("blood (pl. دِمَاء)", "kan (çoğulu «dimâ»)"),
              "dam-tear": ("tears (pl. دُمُوع)", "gözyaşı (çoğulu «dumû'»)"),
              "atyab": ("sweeter, more fragrant (an elative)", "daha güzel kokulu (ism-i tafdîl)"),
              "kitab": ("a book; a letter (كِتَابُهُ: his letter)", "kitap; mektup («kitâbuhû»: mektubu)"),
              "kadhaba": ("to lie; يُكْذَبُ: to be belied, given the lie", "yalan söylemek; «yukzebu»: yalanlanmak"),
              "istawa": ("to be equal, to be alike (لَا يَسْتَوِي: they are not alike)", "eşit olmak («lâ yestevî»: bir olmaz)"),
              "rahman": ("al-Raḥmān — in the kunya Abū ʿAbd al-Raḥmān (Ibn al-Mubārak)", "Rahmân — Ebû Abdurrahman (İbnü'l-Mübârek) künyesinde"),
              "sadaqa-be-true": ("to speak the truth", "doğru söylemek"),
              "shahid-martyr": ("a martyr (one who falls in God's path)", "şehit (Allah yolunda düşen)")}
_bad, OURS = siyar_layers(SLUG, CHAPS)
assert not _bad, ("a printed vowel changed", _bad)
WDIFF = witness_diff(SLUG)
HOCA = [QHD[2], QQA[2],
        ("the witness (Dār al-Ḥadīth) reads «الفضل بن عياض» where the Risāla prints «الفُضَيْلِ بنِ عِيَاضٍ» (s2); the Risāla reading kept and recorded", "şâhit baskı (Dârü'l-Hadîs) Risâle'nin «الفُضَيْلِ بنِ عِيَاضٍ» dediği yerde (s2) «الفضل بن عياض» okur; Risâle okuyuşu korundu ve kaydedildi"),
        ("«الْحَرَمِينِ» — the print's kasra on the mīm is kept by the Siyar rule; the dual of «الْحَرَم» wants «الْحَرَمَيْنِ» (as the title writes it)", "«el-haremîn» — mîmdeki kesre Siyer kuralı gereği korundu; «el-harem»in tesniyesi «el-haremeyn» ister (başlıkta yazıldığı gibi)"),
        ("«لَا يَسْتَوِي وَغُبَارُ …» — the waw taken as extra for the metre, «غُبَارُ» the doer; other versions of the verse have no waw", "«lâ yestevî ve-ğubâru …» — vâv vezin için zâid, «ğubâru» fâil alındı; beytin başka rivayetlerinde vâv yoktur"),
        ("«وَمِائَةٍ» — the kasra on the mīm is ours; the print writes «مائَةٍ» with its silent alif", "«ve-mietin» — mîmdeki kesre bizimdir; baskı sessiz elifiyle «مائَةٍ» yazar"),
        ("«مَنْ كَانَ … فَنُحُورُنَا …» — «مَنْ» a noun of condition, the answer a nominal clause with the fa; in the next verse «أَوْ كَانَ» conjoined to the condition", "«men kâne … fe-nuhûrunâ …» — «men» şart ismi, cevap fâ ile isim cümlesi; sonraki beyitte «ev kâne» şarta ma'tûf"),
        ("«لَيْسَ الشَّهِيدُ بِمَيِّتٍ» — the Book's words in sense (Āl ʿImrān 3:169), not a quotation; «لَا يُكْذَبُ» read as a fresh clause (or an adjective of «كِتَابُ»)", "«leyse'ş-şehîdu bi-meyyitin» — Kitab'ın sözü anlamca (Âl-i İmrân 3:169), lafzen alıntı değil; «lâ yukzebu» yeni cümle (ya da «kitâbu»nun na'tı)"),
        ("«نَصِيبِينَ» — the print's fatḥa on the final nūn kept (the name declined on the nūn, or as a diptote)", "«Nusaybîne» — baskının son nûndaki fethası korundu (nûn üzerinde i'rab ya da gayr-i munsarif)")]
MANIFEST = manifest_siyar(SLUG, 6, {"ar": "يَا عَابِدَ الْحَرَمَيْنِ", "en": "O Worshipper of the Two Sanctuaries", "tr": "Ey İki Harem'in Âbidi"},
  {"ar": "رِسَالَةُ ابْنِ الْمُبَارَكِ إِلَى الْفُضَيْلِ", "en": "Ibn al-Mubārak's letter to al-Fuḍayl", "tr": "İbnü'l-Mübârek'in Fudayl'a mektubu"},
  "the entry on ʿAbd Allāh ibn al-Mubārak (no. 112)", "Abdullah b. el-Mübârek maddesi (no. 112)", "تَرْجَمَةُ عَبْدِ اللهِ بْنِ الْمُبَارَكِ (رَقْمُ ١١٢)", 8, "412–413", "vol. 7, p. 386",
  "from «وَرَوَى: عَبْدُ اللهِ بنُ مُحَمَّدٍ» to «صَدَقَ أَبُو عَبْدِ الرَّحْمَنِ وَنَصَحَ» — Muḥammad ibn Abī Sukayna's report, Ibn al-Mubārak's seven verses from Ṭarsūs, and al-Fuḍayl's answer",
  "«وَرَوَى: عَبْدُ اللهِ بنُ مُحَمَّدٍ»den «صَدَقَ أَبُو عَبْدِ الرَّحْمَنِ وَنَصَحَ»e kadar — Muhammed b. Ebî Süküyne'nin rivayeti, İbnü'l-Mübârek'in Tarsus'tan yedi beyti ve Fudayl'ın cevabı",
  "مِنْ «وَرَوَى: عَبْدُ اللهِ بْنُ مُحَمَّدٍ» إِلَى «صَدَقَ أَبُو عَبْدِ الرَّحْمٰنِ وَنَصَحَ»", OURS, WDIFF, hoca=HOCA,
  dropped_en="its marks «(١)» «(٢)» after «الأَطْيَبُ» and «تَلهبُ»; one bayt is one sentence, the print's «...» between the hemistichs riding as «•»",
  dropped_tr="«الأَطْيَبُ» ve «تَلهبُ»den sonraki «(١)» «(٢)» işaretleri; bir beyit bir cümledir, baskının mısralar arasındaki «...» işareti «•» olarak verildi",
  extra_en=QHD[1][0] + QQA[1][0], extra_tr=QHD[1][1] + QQA[1][1], extra_ar=QHD[1][2] + QQA[1][2])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
