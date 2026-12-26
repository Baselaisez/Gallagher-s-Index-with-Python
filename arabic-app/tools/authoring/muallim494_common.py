"""muallim494_common — the series «Öğreten Peygamber ﷺ» / «The Prophet as teacher» (v494-MUA).

It follows the subject of ʿAbd al-Fattāḥ Abū Ghudda's «al-Rasūl al-muʿallim ﷺ wa-asālībuhu fī al-taʿlīm»: how the Prophet ﷺ taught. Every letter comes from
the first source, not from that book; nothing of the book's own prose is copied. The list is research/stories494-mua.json.

  hadith-muallim-abu-umayr              Abū Dāwūd 4969, 7:325      a kind word to a sad child
  hadith-muallim-ma-adadta-laha         al-Bukhārī 6171, 8:40      he turns the question to what the asker needs
  hadith-muallim-abu-rifaa-wa-al-kursi  Muslim 876, 2:597          he leaves his sermon for one learner
  hadith-muallim-al-nakhla              al-Bukhārī 131, 1:38       a riddle
  hadith-muallim-al-khatt-al-murabba    al-Bukhārī 6417, 8:89      a drawing
  hadith-muallim-muawiya-al-sulami      Muslim 537, 1:381-382      a mistake put right without a harsh word
  hadith-muallim-sahl-*                 four easy retellings of ours, each ending with the way to the received report (Seri492.ASL)

RULES. Only reports that are sound (the two Ṣaḥīḥs, or graded). In a retelling the narrator's sentences are ours; the words of the Prophet ﷺ are the
received ones, copied token by token out of the received package (FROM), never simplified; no scene, no feeling and no word is added.
The kit is nukat491_common.py's (over v380's and v376-STO's), untouched. Added: the three ḥadīth books, the signs «ﷺ» and «﵁» read as the words they stand
for, and the few wordings the reports need. No sentence of these texts is given a sound.
"""
import json, re, sys
import nukat491_common as _n
from nukat491_common import *              # noqa: F401,F403
from nukat491_common import _k, _ns, ROOT, VK
from tabaqat_common import PRE_TXT

LIST494 = json.loads((ROOT / "research/stories494-mua.json").read_text(encoding="utf-8"))
SLUGS494 = tuple(LIST494["slugs"]); SAHL494 = tuple(LIST494["sahl"])
_k.SLUGS376 = tuple(sorted(set(_k.SLUGS376) | set(SLUGS494) | set(SAHL494))); _ns["SLUGS376"] = _k.SLUGS376
_k.PUBLISHED = "2026-12-25"

_span0 = _k.span_text
def _span(slug): return _span0(slug).replace("ﷺ", " صلى الله عليه وسلم ").replace("﵁", " رضي الله عنه ")
_k.span_text = _span

_k.BOOK.update({
 "bukhari": ("«صَحِيحِ الْبُخَارِيِّ» لِأَبِي عَبْدِ اللَّهِ مُحَمَّدِ بْنِ إِسْمَاعِيلَ الْبُخَارِيِّ (ت ٢٥٦ هـ)، الطَّبْعَةُ السُّلْطَانِيَّةُ، بُولَاقُ ١٣١١ هـ، صَوَّرَتْهَا دَارُ طَوْقِ النَّجَاةِ (الشَّامِلَةُ ١٦٨١)",
             "«Ṣaḥīḥ al-Bukhārī» by Abū ʿAbd Allāh Muḥammad ibn Ismāʿīl al-Bukhārī (d. 256 AH), the Sulṭāniyya edition, Būlāq 1311 AH, reprinted by Dār Ṭawq al-Najāh (Shamela book 1681)",
             "Ebû Abdillâh Muhammed b. İsmâîl el-Buhârî'nin (ö. 256) «Sahîh-i Buhârî»si, Sultâniyye baskısı, Bulak 1311, Dâru Tavkı'n-Necât tıpkıbasımı (Şâmile kitap 1681)"),
 "muslim": ("«صَحِيحِ مُسْلِمٍ» لِأَبِي الْحُسَيْنِ مُسْلِمِ بْنِ الْحَجَّاجِ الْقُشَيْرِيِّ (ت ٢٦١ هـ)، بِتَحْقِيقِ مُحَمَّدٍ فُؤَادِ عَبْدِ الْبَاقِي (الشَّامِلَةُ ١٧٢٧)",
            "«Ṣaḥīḥ Muslim» by Abū al-Ḥusayn Muslim ibn al-Ḥajjāj al-Qushayrī (d. 261 AH), ed. Muḥammad Fuʾād ʿAbd al-Bāqī (Shamela book 1727)",
            "Ebü'l-Hüseyn Müslim b. el-Haccâc el-Kuşeyrî'nin (ö. 261) «Sahîh-i Müslim»i, nşr. Muhammed Fuâd Abdülbâkī (Şâmile kitap 1727)"),
 "abudawud": ("«سُنَنِ أَبِي دَاوُدَ» لِسُلَيْمَانَ بْنِ الْأَشْعَثِ السِّجِسْتَانِيِّ (ت ٢٧٥ هـ)، بِتَحْقِيقِ شُعَيْبٍ الْأَرْنَاؤُوطِ وَمُحَمَّدِ كَامِل قَرَه بَلِّلِي، دَارُ الرِّسَالَةِ الْعَالَمِيَّةِ (الشَّامِلَةُ ١١٧٣٥٩)",
              "«Sunan Abī Dāwūd» by Sulaymān ibn al-Ashʿath al-Sijistānī (d. 275 AH), ed. Shuʿayb al-Arnaʾūṭ and Muḥammad Kāmil Qarah Balilī, Dār al-Risāla al-ʿĀlamiyya (Shamela book 117359)",
              "Süleymân b. el-Eş'as es-Sicistânî'nin (ö. 275) «Sünen-i Ebî Dâvûd»u, thk. Şuayb el-Arnaût ve Muhammed Kâmil Karabelli, Dârü'r-Risâleti'l-Âlemiyye (Şâmile kitap 117359)"),
})
VOWEL_FULL = ("الضَّبْطُ: النَّصُّ الْمَطْبُوعُ مَضْبُوطٌ، فَأُبْقِيَ ضَبْطُهُ بِرَسْمِ الْمَكْتَبَةِ إِلَّا مَا ذُكِرَ، وَمَا تَرَكَهُ بِلَا شَكْلٍ فَمِنْ ضَبْطِنَا، وَكَذَلِكَ تَقْطِيعُ الْجُمَلِ. ",
              "VOWELLING: the print is vowelled; its vowels are kept, set in the app's spelling, but for those named here; the few letters it leaves bare are vowelled by us, and the division into sentences is ours. ",
              "HAREKE: baskı harekelidir; harekeleri, burada adı geçenler dışında, uygulamanın imlâsıyla korunmuştur; harekesiz bıraktığı birkaç harfin harekesi ve cümlelere bölme bize aittir. ")
_k.VOW["full"] = VOWEL_FULL      # ilm380_common.py's own wording
SIGN_ = ("وَعَلَامَةُ «ﷺ» فِي الْمَطْبُوعِ مَكْتُوبَةٌ هُنَا بِأَلْفَاظِهَا. ", "The print's sign «ﷺ» is written out here in its words. ", "Baskıdaki «ﷺ» işareti burada kelimeleriyle yazıldı. ")
def SERIES(ar, en, tr):
    """the line of the series: what it follows; ar / en / tr = where the report stands in his book (its heading)"""
    return ("هَذِهِ السِّلْسِلَةُ تَتْبَعُ مَوْضُوعَ كِتَابِ «الرَّسُولُ الْمُعَلِّمُ ﷺ وَأَسَالِيبُهُ فِي التَّعْلِيمِ» لِعَبْدِ الْفَتَّاحِ أَبِي غُدَّةَ (ت ١٤١٧ هـ)، وَالنُّصُوصُ مِنْ مَصَادِرِهَا الْأُولَى؛ وَهَذَا الْخَبَرُ فِي كِتَابِهِ " + ar + ". ",
            "THE SERIES follows the subject of ʿAbd al-Fattāḥ Abū Ghudda's (d. 1417 AH) book «al-Rasūl al-muʿallim ﷺ wa-asālībuhu fī al-taʿlīm» (The Messenger as teacher, and his ways of teaching); the texts are from their first sources. In his book this report stands " + en + ". ",
            "DİZİ, Abdülfettâh Ebû Gudde'nin (ö. 1417) «er-Resûlü'l-muallim ﷺ ve esâlîbühû fi't-ta'lîm» (Öğretmen Olarak Peygamber ve Öğretme Yolları) kitabının konusunu izler; metinler ilk kaynaklarındandır. Bu haber onun kitabında " + tr + ". ")
def SOUND(ar, en, tr): return ("الصِّحَّةُ: " + ar + ". ", "SOUNDNESS: " + en + ". ", "SIHHAT: " + tr + ". ")

# ---- who is meant -----------------------------------------------------------------------------------------------------------
NABI = ("النَّبِيِّ", "the Prophet", "Peygamber"); ALLAH_ = ("اللَّهِ", "God", "Allah")
YURWA = ("بِفِعْلٍ مَحْذُوفٍ تَقْدِيرُهُ: يُرْوَى", "a verb left out: «it is related»", "mahzûf «rivayet edilir» fiiline")
ON = lambda ar, en, tr: ("، مُتَعَلِّقٌ بِـ«" + ar + "»", "; it hangs on «" + en + "»", "; " + tr + " müteallik")      # a ẓarf and what it hangs on
def NABI_N(role, case=None, p=None, pre=(), by=None, note=("", "", ""), full=None):
    """«النَّبِيُّ صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ» in a seat: the five tokens"""
    c = case or {"fail": "raf", "ismk": "raf", "maful": "nasb", "majr": "jarr", "mi": "jarr"}[role]
    return [NOUN(full or {"raf": "النَّبِيُّ", "nasb": "النَّبِيَّ", "jarr": "النَّبِيِّ"}[c], "nabi", role, c, pre=pre, by=by, note=note)] + SALLA(p)
def YA_RASUL(p=None):
    """«يَا رَسُولَ اللَّهِ»"""
    return [YA(), NOUN("رَسُولَ", "rasul", "munada", mudaf=True, g=["vocative-munada"]), ALLAH_MI(p)]
KHM_FIRST = ("بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ", "an omitted predicate placed first", "öne alınmış mahzûf habere")
HAL_J = (" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ", "; the clause is a ḥāl, in the seat of nasb", "; cümle hâldir, mahallen mansûb")
SADD = (" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ سَدَّتْ مَسَدَّ الْمَفْعُولِ", "; the sentence stands in the place of the object, in the seat of nasb", "; cümle mef'ûlün yerini tutar, mahallen mansûb")
def MA_WHAT(seat="mubt", p=None):
    """the question «مَا»: the mubtadaʾ, or the object put first"""
    return MA_Q(p=p) if seat == "mubt" else MA_Q(("مَفْعُولٌ بِهِ مُقَدَّمٌ", "the object, placed first", "öne alınmış mef'ûlün bih"), p=p, case="نَصْبٍ", case_en="nasb", case_tr="mansûb")
def LAKINNI(p=None):
    """«وَلَكِنِّي»"""
    return tok("وَلَكِنِّي", "lakinna", "part", ["inna-wa-akhawatuha", "al-bariz-al-muttasil", "ya-al-mutakallim"], "الْوَاوُ عَاطِفَةٌ، وَلَكِنَّ حَرْفُ اسْتِدْرَاكٍ وَنَصْبٍ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ نَصْبٍ اسْمُهَا.",
               "The waw conjoins; لَكِنَّ «but», a sister of إِنَّ; the ya «I» is its noun, in the seat of nasb.", "Vâv atıf; «lâkinne» istidrâk ve nasb harfi; yâ (ben) ismi, mahallen mansûb.", punct=p,
               segments=[seg("وَ", "wa", "conj"), seg("لَكِنِّ", "lakinna", "part"), seg("ي", "pron-1s", "pron")])
KH_LAKIN = (" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «لَكِنَّ»", "; the clause is the predicate of لَكِنَّ, in the seat of raf'", "; cümle «lâkinne»nin haberi olarak mahallen merfû")
def ANNA_REPORT(full="أَنَّ"):
    """«عَنْ … أَنَّ …»: the maṣdar is what is related"""
    return INNA_P(full, "anna", cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ مِنْهَا وَمِنْ جُمْلَتِهَا نَائِبُ فَاعِلِ «يُرْوَى» الْمَحْذُوفِ", "; the maṣdar it makes is what «is related»", "; cümlesiyle yaptığı masdar mahzûf «rivayet edilir»in nâib-i fâilidir"))
def word494(S):
    """wordings of the shared kit made whole here (its other packages keep theirs): the adjective's «of»; «رَأَى / رَمَى» named by their own letters, not by what is
    left before a pronoun; one «لَا» for the «لَا» after «وَ»; one small letter after a semicolon; and an answer without a fa: the VERB has the seat of jazm, not the clause"""
    for s in S:
        for t in s["tokens"]:
            x = t["irab"]
            x["en"] = re.sub("; (The|A|An) (?=[a-z])", lambda m: "; " + m.group(1).lower() + " ", x["en"].replace("An adjective (naʿt) «", "An adjective (naʿt) of «"))
            x["tr"] = x["tr"].replace("; İsim, ", "; isim, ")
            for a, b in (("وَرَآ فِعْلٌ", "وَرَأَى فِعْلٌ"), ("وَرَمَا فِعْلٌ", "وَرَمَى فِعْلٌ"), ("وَلَا لَا زَائِدَةٌ", "وَلَا زَائِدَةٌ"), ("وَالْجُمْلَةُ جَوَابُ الشَّرْطِ فِي مَحَلِّ جَزْمٍ", "وَالْفِعْلُ فِي مَحَلِّ جَزْمٍ جَوَابُ الشَّرْطِ")):
                x["ar"] = x["ar"].replace(a, b)
    return S
LA_ZAIDA = ("لَا زَائِدَةٌ لِتَأْكِيدِ النَّفْيِ", "لَا repeated to press the denial home", "nefyi pekiştirmek için tekrarlanan «lâ»")
def WALA(p=None):
    """«وَلَا» before a noun, after a denial"""
    return PART("وَلَا", "la-nafiya", LA_ZAIDA[0] + "، حَرْفٌ مَبْنِيٌّ عَلَى السُّكُونِ لَا عَمَلَ لَهُ.", "«nor»: " + LA_ZAIDA[1] + "; it governs nothing.", "«ne de»: " + LA_ZAIDA[2] + "; amel etmez.", ["la-nafiya", "atf-nasaq"], pre=("wa",), p=p)
def finish(SLUG, TITLES, CHAPS, *a, **k):
    from qissa_core.rule_extractor.shawahid import locked_hit      # the wall of the locked ḥadīth test: asked by hash, the file is never opened
    w = [DIA_.sub("", t["surface"]["full"]) for S in flat494(CHAPS) for s in S for t in s["tokens"]]
    bare = [x for i, x in enumerate(w) if not (x in ("صلى", "وسلم") or (x in ("الله", "عليه") and "صلى" in w[max(0, i - 2):i]))]
    assert not locked_hit(w) and not locked_hit(bare), ("the wall of the locked hadith test", SLUG)
    for S in CHAPS: word494(S)
    return _n.finish(SLUG, TITLES, CHAPS, *a, **k)
DIA_ = re.compile("[ً-ْٰ]")
sys.path.insert(0, str(ROOT))
def flat494(CHAPS):
    """a helper may give several tokens at once"""
    def f(ts):
        out = []
        for t in ts: out += f(t) if isinstance(t, list) else [t]
        return out
    for S in CHAPS:
        for s in S: s["tokens"] = f(s["tokens"])
    return CHAPS
def MIMMA_OF(hang, p=None):
    """«مِمَّا»: of what (the مِنْ of «some of»)"""
    t = MIMMA(hang, p); t["irab"]["en"] = t["irab"]["en"].replace("مِنْ «than»", "مِنْ «of, some of»"); t["irab"]["tr"] = t["irab"]["tr"].replace("«min» cer harfi", "«Min» (bir kısmı) cer harfi"); return t
def QALA_KH(ref, p=":"):
    """«أَنَّ رَسُولَ اللَّهِ … قَالَ»: the clause is the predicate of أَنَّ"""
    return VERB("قَالَ", "qala", "m", g=["hollow-verbs"], hid="هُوَ", ref=ref, cl=ADD(KH_ANNA, ("، وَمَا بَعْدَهُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ", "; what follows is what is said, in the seat of nasb", "; sonrası mekūlü'l-kavl, mahallen mansûb")), p=p)
def KANA_US(full, hid=None, ref=None):
    """«أَنْ تَكُونَ / أَنْ يَكُونَ»: kāna's present verb in nasb"""
    a, e, t = "فِعْلٌ مُضَارِعٌ نَاقِصٌ مَنْصُوبٌ بِـ«أَنْ» وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ", "An incomplete present verb in nasb after أَنْ, by the fatḥa", "«En» ile mansûb nâkıs muzâri, fetha ile"
    if hid:
        he, ht = HID_NAME[hid]
        a += "، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: " + hid + "، يَعُودُ عَلَى " + ref[0]; e += "; its noun is the hidden «" + he + "» (" + ref[1] + ")"; t += "; ismi gizli «" + ht + "» (" + ref[2] + ")"
    else: a += "، وَاسْمُهُ يَأْتِي بَعْدَهُ"; e += "; its noun follows"; t += "; ismi sonra gelir"
    return tok(full, "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs", "an-masdariyya"], a + ".", e + ".", t + ".")
PRE_TXT["fa-itirad"] = ("الْفَاءُ اسْتِئْنَافِيَّةٌ، وَ", "The fa resumes; ", "Fâ isti'nâf içindir; ")
OWN494 = ("abu-umayr-boy", "nughar", "nughayr", "abu-rifaa", "qaima-leg", "murabba", "nahasha", "muawiya-al-sulami", "al-hakam-name", "sulami-nisba", "atasa", "thukl", "sammata", "kahara", "takbir")      # the words these reports brought to the shelf
