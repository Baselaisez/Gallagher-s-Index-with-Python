"""Author content/samples/adhkiya-sulayman-wa-al-iwazz — Sulaymān and the goose thief (v376-STO).

RECEIVED TEXT, VERBATIM: Ibn al-Jawzī, Kitāb al-Adhkiyāʾ (Shamela 6938), p. 17 (Shamela p. 13), one report from Muḥammad ibn Kaʿb al-Quraẓī:
research/sources/adhkiya-sulayman-wa-al-iwazz-src.txt.
Run: python3 tools/authoring/author_adhkiya_sulayman_wa_al_iwazz.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories376_common import *

SLUG = "adhkiya-sulayman-wa-al-iwazz"
SU = ("سُلَيْمَانَ", "Sulaymān", "Süleyman"); MAN = ("الرَّجُلِ", "the man", "adam"); THIEF = ("السَّارِقِ", "the thief", "hırsız")
IK = ("مُحَمَّدِ بْنِ كَعْبٍ", "Muḥammad ibn Kaʿb", "Muhammed b. Ka'b"); NBR = ("الْجَارِ السَّارِقِ", "the neighbour who steals", "hırsız komşu")
TITLES = [{"ar": "سَارِقُ الْإِوَزِّ", "en": "The Goose Thief", "tr": "Kaz Hırsızı"}]
S1 = [
 SEN(1, "Muḥammad ibn Kaʿb al-Quraẓī told us, he said: A man came to Sulaymān the Prophet (may God bless him and give him peace)", "Muhammed b. Ka'b el-Kurazî bize anlattı, dedi ki: Bir adam Peygamber Süleyman'a (sallallâhu aleyhi ve sellem) geldi",
 [ISNAD_HADDATHANA(), NAME("مُحَمَّدُ", "muhammad", "fail", note=NT), BN("raf", IK), NAME("كَعْبٍ", "kab-qurazi", "mi"),
  NAME("الْقُرَظِيُّ", "qurazi", "naat", "raf", of=IK), QALA_HID(IK),
  VERB("جَاءَ", "jaa", "m", g=["hollow-verbs", "mahmuz-verbs"], doer_after=True), NOUN("رَجُلٌ", "rajul", "fail"),
  PREPT("إِلَى", "ila", hg("جَاءَ", "came", "«câe»ye")), NAME("سُلَيْمَانَ", "sulayman", "majr", by="إِلَى", dipt="nun"),
  NOUN("النَّبِيِّ", "nabi", "naat", "jarr", of=SU), *SALLA("،")]),
 SEN(2, "and said: «O Prophet of God, I have neighbours who steal my geese.»", "ve dedi ki: «Ey Allah'ın peygamberi! Kazlarımı çalan komşularım var.»",
 [QALA_HID(MAN, pre=("fa",)), YA(), NOUN("نَبِيَّ", "nabi", "munada", mudaf=True), ALLAH_MI("،"),
  INNA_P("إِنَّ", "inna"),
  PRON_J("لِي", "li", "ي", KHM("خَبَرِ إِنَّ مُقَدَّمٍ", "predicate of إِنَّ, placed first", "inne'nin öne alınmış haberine"), ref=MAN),
  NOUN("جِيرَانًا", "jar", "isminnam"),
  VERB("يَسْرِقُونَ", "saraqa", "u5", g=["afal-khamsa"], cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ نَعْتٌ لِـ«جِيرَانًا»", "; the clause is an adjective of «neighbours», in the seat of nasb", "; cümle «cîrânen»in na'tı, mahallen mansûb")),
  NOUN("إِوَزِّي", "iwazz", "maful", sign="ya", enc="ي", ref=MAN, p=".")]),
 SEN(3, "So he called out: «Come to the prayer, all together!»", "Bunun üzerine Süleyman: «Toplanın, namaza!» diye seslendi.",
 [VERB("فَنَادَى", "nada", "ma", g=["naqis-verbs"], form="form-iii-verbs", hid="هُوَ", ref=SU, pre=("fa",), p=":"),
  NOUN("الصَّلَاةَ", "salat", "maful", note=(" — لِفِعْلٍ مَحْذُوفٍ تَقْدِيرُهُ: اُحْضُرُوا", " — of a verb left unsaid: «come to»", " — mahzûf bir fiilin: «hazır olun»"), g=["hadhf-wa-taqdir"]),
  NOUN("جَامِعَةً", "jamia", "hal", p=".")]),
 SEN(4, "Then he preached to them, and said in his sermon:", "Sonra onlara hutbe verdi ve hutbesinde dedi ki:",
 [PART("ثُمَّ", "thumma", "حَرْفُ عَطْفٍ لِلتَّرْتِيبِ وَالتَّرَاخِي مَبْنِيٌّ عَلَى الْفَتْحِ.", "ثُمَّ «then» conjoins, in order and after a while.", "«Sümme» tertîb ve terâhî ile atıf harfi.", ["atf-nasaq"]),
  VERB("خَطَبَهُمْ", "khataba-sermon", "m", hid="هُوَ", ref=SU, enc="هُمْ", encref=("النَّاسِ", "the people", "insanlar")),
  QALA_HID(SU, p=None, pre=("fa",)), PREPT("فِي", "fi", hg("قَالَ", "said", "«kâle»ye")), NOUN("خُطْبَتِهِ", "khutba", "majr", by="فِي", enc="هِ", ref=SU, p=":")]),
 SEN(5, "«And one of you steals his neighbour's geese, then enters the mosque with the feathers on his head!»", "«Biriniz komşusunun kazını çalıyor, sonra başında tüylerle mescide giriyor!»",
 [NOUN("وَأَحَدُكُمْ", "ahad", "mubt", enc="كُمْ", ref=("السَّامِعِينَ", "the listeners", "dinleyenler"), pre=("wa-isti",)),
  VERB("يَسْرِقُ", "saraqa", "u", hid="هُوَ", ref=NBR, cl=KH_MUB_CL),
  NOUN("إِوَزَّ", "iwazz", "maful", mudaf=True), NOUN("جَارِهِ", "jar", "mi", enc="هِ", ref=NBR),
  PART("ثُمَّ", "thumma", "حَرْفُ عَطْفٍ لِلتَّرْتِيبِ وَالتَّرَاخِي مَبْنِيٌّ عَلَى الْفَتْحِ.", "ثُمَّ «then» conjoins, in order and after a while.", "«Sümme» tertîb ve terâhî ile atıf harfi.", ["atf-nasaq"]),
  VERB("يَدْخُلُ", "dakhala", "u", hid="هُوَ", ref=NBR, cl=ATF_CL),
  NOUN("الْمَسْجِدَ", "masjid", "maful", note=(" — عَلَى السَّعَةِ (وَقِيلَ: ظَرْفُ مَكَانٍ)", " — by extension (or an adverb of place)", " — genişleme yoluyla (ya da mekân zarfı)")),
  NOUN("وَالرِّيشُ", "rish", "mubt", pre=("wa-hal",)),
  PREPT("عَلَى", "ala", KHM("خَبَرِ الْمُبْتَدَأِ، وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ", "predicate, and the sentence is a ḥāl", "habere; cümle hâldir;")),
  NOUN("رَأْسِهِ", "ras", "majr", by="عَلَى", enc="هِ", ref=NBR, p=".")]),
 SEN(6, "A man wiped his head,", "Bir adam başını sıvazladı;",
 [VERB("فَمَسَحَ", "masaha", "m", doer_after=True, pre=("fa",)), NOUN("رَجُلٌ", "rajul", "fail"),
  NOUN("بِرَأْسِهِ", "ras", "majr", pre=("bi",), enc="هِ", ref=THIEF, note=HG(hg("مَسَحَ", "wiped", "«meseha»ya")), p="،")]),
 SEN(7, "and Sulaymān said: «Take him: he is your man.»", "Süleyman da: «Onu yakalayın! Aradığınız adam odur» dedi.",
 [QALA_AFTER(pre=("fa",)), NAME("سُلَيْمَانُ", "sulayman", "fail", dipt="nun", p=":"),
  VERB("خُذُوهُ", "akhadha", "amrw", g=["mahmuz-verbs", "imperative-amr"], enc="هُ", encref=THIEF, cl=MAQUL),
  INNA_P("فَإِنَّهُ", "inna", enc="هُ", ref=THIEF, pre=("fa-isti",)),
  NOUN("صَاحِبُكُمْ", "sahib", "khinna", enc="كُمْ", ref=("الْقَوْمِ", "the people", "topluluk"), p=".")]),
]
NEW = {
 "kab-qurazi": NP("كَعْب", "Kaʿb — in «Muḥammad ibn Kaʿb al-Quraẓī», a Successor of Medina (d. c. 118 AH), known for tafsīr", "Ka'b — «Muhammed b. Ka'b el-Kurazî» adında; tefsirle tanınan Medineli tâbiî (ö. y. 118)", level=4),
 "qurazi": NP("الْقُرَظِيّ", "al-Quraẓī — of Banū Qurayẓa (by descent)", "el-Kurazî — (soyca) Benî Kurayza'dan", level=4),
 "iwazz": NN("إِوَزّ", "أ و ز", "geese (one: إِوَزَّة)", "kazlar (tekili إِوَزَّة)", level=2),
 "rish": NN("رِيش", "ر ي ش", "feathers", "tüyler", level=2),
}
GLOSS_HERE = {"jamia": ("gathering all together (الصَّلَاةَ جَامِعَةً: «come to the prayer, all together!», the old call for an assembly)", "toplayan («es-salâte câmiaten»: «toplanın, namaza!», eski toplanma çağrısı)"),
              "rajul": ("a man", "adam"), "sahib": ("the man meant, the one you seek; companion", "aranan kişi; arkadaş"), "ahad": ("one (of a group)", "(bir topluluktan) biri"), "salat": ("prayer (ṣalāh)", "namaz")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "عَرَفَهُ سُلَيْمَانُ بِكَلِمَةٍ وَاحِدَةٍ", "en": "Sulaymān finds the thief with one sentence of a sermon", "tr": "Süleyman hırsızı hutbedeki tek bir cümleyle bulur"},
    "adhkiya", ("ص ١٧ (صَفْحَةُ الشَّامِلَةِ ١٣)", "p. 17 (Shamela p. 13)", "s. 17 (Şâmile s. 13)"),
    ("خَبَرٌ وَاحِدٌ تَامٌّ مِنْ «حَدَّثَنَا مُحَمَّدُ بْنُ كَعْبٍ» إِلَى «فَإِنَّهُ صَاحِبُكُمْ»", "one whole report, from «حدثنا محمد بن كعب القرظي» to «فإنه صاحبكم»", "«حدثنا محمد بن كعب القرظي»den «فإنه صاحبكم»e kadar tam bir haber"),
    kept=[("الصَّلَاةُ عَلَى سُلَيْمَانَ كَمَا فِي النَّصِّ", "the prayer after Sulaymān's name; the e-text writes «أوزي» and «أوز» with the hamza above, set here as the dictionaries have it, «إِوَزّ»", "Süleyman'ın adından sonraki duâ; elektronik metin hemzeyi üstte yazar («أوزي»، «أوز»), burada sözlüklerdeki gibi «إِوَزّ» yazıldı")],
    extra=("", "A TALE, NOT A ḤADĪTH OF THE PROPHET ﷺ: the book gives it from a Successor, with no chain behind him; it is told for the wit of the judge. ", "BU BİR HİKÂYEDİR, Hz. Peygamber'in ﷺ HADİSİ DEĞİLDİR: kitap onu bir tâbiîden, senetsiz nakleder; hâkimin zekâsı için anlatılır. "),
    hoca=[("«الصلاة جامعة» vowelled in nasb twice (اُحْضُرُوا الصَّلَاةَ … جَامِعَةً); raf' of both (الصَّلَاةُ جَامِعَةٌ) is also received", "«الصلاة جامعة» iki kelimede de mansûb okundu; ikisinin de merfû okunuşu (الصَّلَاةُ جَامِعَةٌ) da vârittir"),
          ("a report about a prophet from Muḥammad ibn Kaʿb with no chain (isrāʾīliyyāt): told as a tale of wit", "bir peygamber hakkında Muhammed b. Ka'b'dan senetsiz haber (isrâiliyyât): zekâ hikâyesi olarak anlatıldı")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE)
