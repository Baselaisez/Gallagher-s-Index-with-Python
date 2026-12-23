"""research/bayan-passages-379.json — the likenesses (tashbīh, istiʿāra) of the seven packages bayan-*, labelled for the course in balāgha (v379-STO).

The rule of every label is a book's (al-Qazwīnī's Talkhīṣ, al-Jurjānī's Asrār: the author's own sentence, copied by script from the page); WHICH words of a
passage are the two sides, the particle and the point of likeness is judged by us, except where the author of the passage names the sides himself.
Spans are token numbers of the built package, counted from 0, both ends inside; `ar` is read back from the package, never typed.
Used by the course only: kept out of every measure and every training set.
Run: python3 tools/authoring/bayan_labels379.py [--check] [--rules <folder of the downloaded books>]
"""
import json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; OUT = ROOT / "research/bayan-passages-379.json"
SH, IH, YE, IL, BI, JU, AM = ("bayan-shajarat-al-sana", "bayan-kalimat-ibn-hazm", "bayan-yawm-al-id", "bayan-al-ilm-wa-al-amal", "bayan-al-rajul-fi-al-bir", "bayan-jurh-al-lisan", "bayan-amthilat-al-tashbih")
# ---- the rules: (book, page of the site, first words, last words) --------------------------------------------------------------
TAL = ("5006", "al-Qazwīnī (d. 739 AH), Talkhīṣ al-Miftāḥ, as printed before al-Aṭwal of al-Isfarāyīnī, ed. Hindāwī, Dār al-Kutub al-ʿIlmiyya (Shamela 13680)", "1:")
ASR = ("2878", "al-Jurjānī (d. 471 AH), Asrār al-balāgha, ed. Maḥmūd Shākir (Shamela 8187)", "p. ")
DAS = ("8386", "al-Dasūqī (d. 1230 AH), Ḥāshiya ʿalā Mukhtaṣar al-Maʿānī, ed. Hindāwī, al-Maktaba al-ʿAṣriyya (Shamela 147062)", "3:")
RULES = {
 "tools": (TAL, 79, "وأداته: (الكاف)", "وما فى معناها."), "verb": (TAL, 79, "وقد يذكر فعل ينبئ عنه", "إن قرب"),
 "muakkad": (TAL, 84, "إما مؤكد، وهو", "ما حذفت أداته"), "mursal": (TAL, 84, "أو مرسل، وهو", "كما مر."), "idafa": (TAL, 84, "ومنه نحو [الكامل]", "لجين الماء"),
 "mujmal": (TAL, 82, "إما مجمل، وهو", "«زيد كالأسد»"), "wasf": (TAL, 82, "منه: ما لم يذكر فيه وصف", "ما ذكر فيه وصفهما"), "wasf-mushabbah": (DAS, 1683, "ترك المصنف ما ذكر فيه وصف المشبه فقط", "فى كلامهم"),
 "mufassal": (TAL, 82, "وإما مفصل، وهو", "وجهه"), "tamthil": (TAL, 82, "إما تمثيل", "من متعدد"),
 "mafruq": (TAL, 81, "أو مفروق؛", "عنم"), "taswiya": (TAL, 81, "وإن تعدد طرفه الأول", "فتشبيه التسوية"), "jam": (TAL, 82, "وإن تعدد طرفه الثانى", "فتشبيه الجمع"),
 "baligh": (TAL, 84, "أعلى مراتب التشبيه", "أو مع حذف المشبه"),
 "istiara": (TAL, 86, "وكثيرا ما تطلق الاستعارة", "واللفظ مستعار."), "qarina": (TAL, 87, "وقرينتها: إما أمر واحد", "«رأيت أسدا يرمى»"),
 "tabaiyya": (TAL, 90, "ومدار قرينتها فى الأولين", "وأحيا السماحا"), "radd": (TAL, 94, "واختار رد التبعية", "والتبعية قرينتها"), "murashshaha": (TAL, 91, "ومرشحة: وهى", "المستعار منه"),
 "murakkab": (TAL, 92, "وأما المركب: فهو", "للمبالغة"),
 "asrar-nahw": (ASR, 69, "وعلى هذه الطريقة جرى تمثيل النحو", "أحكام النحو فيه"), "asrar-hujja": (ASR, 90, "ومثال الثاني", "إلا بتأول"), "asrar-alfaz": (ASR, 91, "فمما يشبه الذي بدأت به", "وكالعسل في الحلاوة"),
 "asrar-sarih": (ASR, 238, "وهكذا كان متعاط لتشبيه صريح", "عن موضوعه"), "asrar-marifa": (ASR, 244, "أن التشبيه إذا كان صريحا بالكاف", "وكالنجم"), "asrar-hadhf": (ASR, 244, "فإذا جعلت الاسم المجرور", "وبدر وبحر"),
 "asrar-tashbih": (ASR, 319, "أن لا تطلق الاستعارة على نحو", "هو تشبيه"),
}
H = re.compile("[\u064b-\u0652\u0670\u0640]")
def pull(root):
    out = {}
    for k, (bk, pg, a, z) in RULES.items():
        body = next(j for j in map(json.loads, open(pathlib.Path(root) / bk[0] / "pages.jsonl", encoding="utf-8")) if j["shamela_page_id"] == pg)
        t = re.sub("<[^>]*>", "", body["body"].replace("\r", "\n")); u = ""; ix = []
        for i, c in enumerate(t):
            if not H.match(c): u += c; ix.append(i)
        i = u.index(a); j = u.index(z, i) + len(z)
        s = t[ix[i]:(ix[j] if j < len(ix) else len(t))]
        s = re.sub(r"\(\d+\)|\(٢/ [٠-٩]+\)|\([٠-٩]\)", "", s)                        # the editor's note numbers and the marks of the commentary's pages are not the author's
        out[k] = {"book": bk[1], "page": bk[2] + str(body["page_num"]), "ar": re.sub(r"\s+", " ", s).replace(" ؛", "؛").strip()}
    return out
# ---- the likenesses ------------------------------------------------------------------------------------------------------------
R = []
def T(story, s, m, b, adat, wajh, tam, plain, lost, ch=1, rules=(), author=None, group=None, note=None, jur=False, wasf=None):
    """a tashbīh. Every side = (first, last) in sentence s, or (sentence, first, last); adat / wajh None = not said"""
    R.append(dict(kind="tashbih", story=story, ch=ch, s=s, m=m, b=b, adat=adat, wajh=wajh, tam=tam, plain=plain, lost=lost, rules=list(rules), author=author, group=group, note=note, jur=jur, wasf=wasf))
def I(story, s, sort, lafz, minhu, lahu, qarina, plain, lost, ch=1, rules=(), tarshih=None, note=None):
    """an istiʿāra. sort: tasrihiyya | tamthiliyya; lafz = the lent word"""
    R.append(dict(kind="istiara", story=story, ch=ch, s=s, sort=sort, lafz=lafz, minhu=minhu, lahu=lahu, qarina=qarina, plain=plain, lost=lost, rules=list(rules), tarshih=tarshih, note=note))
YR = ("A year is made of months, days, hours and breaths.", "Yıl aylardan, günlerden, saatlerden ve nefeslerden oluşur."); YL = ("That the small parts grow out of the great one and are there to bear something: a tree is known by its fruit.", "Küçük parçaların büyükten çıktığı ve bir şey vermek için var olduğu: ağaç meyvesiyle bilinir.")
for m, b in (((0, 0), (1, 1)), ((2, 2), (3, 3)), ((4, 4), (5, 5)), ((6, 6), (7, 7)), ((8, 8), (9, 9))):
    T(SH, "s1", m, b, None, None, False, YR, YL, rules=("mafruq", "baligh"), group="year-tree")
I(SH, "s2", "tasrihiyya", (5, 6), ("the fruit of a tree", "ağacın meyvesi"), ("what a man gets at the end from how he spent his year", "kişinin yılını nasıl geçirdiğinin sonucu"), (1, 4), ("What he gets for it is good.", "Bunun karşılığı güzeldir."), ("The tie with the tree of the first line: the end is not given from outside, it grew.", "İlk satırdaki ağaçla bağ: sonuç dışarıdan verilmez, yetişmiştir."))
T(SH, "s3", (4, 4), (5, 5), None, None, False, ("What he gets for it is bad.", "Bunun karşılığı kötüdür."), ("The bitterness on the tongue: colocynth looks like a fruit and cannot be eaten.", "Dildeki acılık: ebucehil karpuzu meyveye benzer ama yenmez."), rules=("baligh",))
HT = ("Sincerity and tawḥīd in the heart bring forth deeds, and the deeds a good life.", "Kalpteki ihlâs ve tevhid amel doğurur, amel de hoş bir hayat."); HL = ("One picture for the hidden, the seen and the outcome: root, branch and fruit.", "Gizli, görünen ve sonuç için tek bir resim: kök, dal ve meyve.")
T(SH, "s5", (0, 1), (2, 2), None, None, False, HT, HL, rules=("taswiya", "baligh"), group="tawhid-tree")
T(SH, "s5", (6, 6), (5, 5), None, None, False, HT, HL, rules=("mafruq", "baligh"), group="tawhid-tree", note="the image stands first (the predicate «its branches» before the deeds, or the other way round)")
T(SH, "s6", (1, 8), (0, 0), None, None, False, HT, HL, rules=("mafruq", "baligh"), group="tawhid-tree")
T(SH, "s7", (8, 12), (2, 3), (0, 0), (4, 7), False, ("The good that comes of tawḥīd in this world does not end and is not withheld.", "Tevhidin dünyadaki iyiliği bitmez ve esirgenmez."), ("That it is a foretaste of the Garden.", "Bunun Cennetin bir ön tadı olduğu."), note="«كَذَلِكَ» (token 13) takes the particle up again")
ST = ("Shirk, lying and showing off in the heart bring fear and grief here and punishment there.", "Kalpteki şirk, yalan ve gösteriş burada korku ve keder, orada azap getirir."); SL = ("That it is the same law as in the good tree: what stands in the heart bears after its kind.", "İyi ağaçtakiyle aynı kanun olduğu: kalpte ne varsa kendi cinsinden meyve verir.")
T(SH, "s8", (0, 2), (3, 3), None, None, False, ST, SL, rules=("taswiya", "baligh"), group="shirk-tree")
T(SH, "s9", (3, 9), (0, 0), None, None, False, ST, SL, rules=("mafruq", "baligh"), group="shirk-tree"); T(SH, "s10", (3, 5), (0, 0), None, None, False, ST, SL, rules=("mafruq", "baligh"), group="shirk-tree")

T(IH, "s1", (0, 4), (5, 7), (5, 5), None, True, ("To spend oneself on worldly goods is a bad bargain.", "Kendini dünya malına harcamak kötü bir alışveriştir."), ("How bad: the reader sees the ruby leave the hand and the pebble come into it.", "Ne kadar kötü olduğu: okuyan, yakutun elden çıkıp çakılın geldiğini görür."))
T(IH, "s2", (0, 6), ("s3", 0, 6), ("s3", 0, 0), (7, 8), True, ("Teaching people what they cannot bear harms them.", "İnsanlara kaldıramayacakları şeyi öğretmek onlara zarar verir."), ("That the thing itself is good: honey is honey, the fault is in the fever.", "Şeyin kendisinin iyi olduğu: bal baldır, kusur hummadadır."), rules=("jam",), group="teaching")
T(IH, "s2", (0, 6), ("s4", 1, 9), ("s4", 1, 1), (7, 8), True, ("Teaching people what they cannot bear harms them.", "İnsanlara kaldıramayacakları şeyi öğretmek onlara zarar verir."), ("That even the finest scent hurts an aching head.", "En güzel kokunun bile ağrıyan başa dokunduğu."), rules=("jam",), group="teaching")
T(IH, "s5", (0, 1), (2, 3), (2, 2), None, True, wasf=("bihi", (4, 9)), plain=("Deep sciences help able minds and confuse weak ones.", "Derin ilimler güçlü zihinlere yarar, zayıf olanları şaşırtır."), lost=("That one and the same thing does both, by the body it enters.", "İkisini de aynı şeyin yaptığı; farkın girdiği bedende olduğu."))
T(IH, "s6", (1, 1), (2, 2), (2, 2), None, True, wasf=("bihi", (3, 6)), plain=("Have some dealings with people, but not too close.", "İnsanlarla görüş ama fazla içli dışlı olma."), lost=("The measure: warmth at one step, burning at the next.", "Ölçü: bir adımda ısınmak, bir sonrakinde yanmak."), note="the likened is the pronoun «هُمْ» inside the word «اجْعَلْهُمْ» (people)")
T(IH, "s7", (3, 3), (4, 5), (0, 0), None, True, wasf=("bihi", ("s8", 8, 11)), plain=("In this world some go and others come.", "Bu dünyada kimi gider kimi gelir."), lost=("The turning wheel behind the figures: no one there moves by himself.", "Suretlerin arkasında dönen çark: orada kimse kendiliğinden hareket etmez."), note="«أَشْبَهُ مَا رَأَيْتُ بِالدُّنْيَا»: the word of likening is أَشْبَه; in the wording the shadow play is what «is most like», the sense is what this world is like")
T(IH, "s9", (0, 1), (2, 3), (2, 2), None, True, wasf=("bihi", (4, 7)), plain=("To reprove a friend may make the friendship pure or end it.", "Dosta sitem dostluğu arındırabilir de bitirebilir de."), lost=("The heat of it, and that there is no way back to what was before the fire.", "Onun harareti ve ateşten önceki hâle dönüş olmadığı."))

T(YE, "s1", (5, 5), (6, 6), (4, 4), None, True, ("The feast made me think of the Rising.", "Bayram bana kıyameti düşündürdü."), ("That everything he then sees has its counterpart there.", "Bundan sonra gördüğü her şeyin orada bir karşılığı olduğu."), author=(4, 6), rules=("verb",))
T(YE, "s2", (5, 7), (8, 13), (8, 8), None, True, ("They woke up and went out to the feast.", "Uyandılar ve bayrama çıktılar."), ("Sleep as death, the house as grave, the place of prayer as the gathering, each in its place.", "Uyku ölüm, ev kabir, namazgâh mahşer; her biri yerli yerinde."))
T(YE, "s5", (8, 8), (2, 6), (7, 7), (9, 11), False, ("The unjust will be humbled at the Rising.", "Zalimler kıyamette aşağılanır."), ("The crush of the crowd, felt in the feet.", "Kalabalığın ezmesi, ayaklarda duyulur."))
T(YE, "s6", (5, 8), (0, 3), (4, 4), (1, 1), False, ("The godfearing will be honoured before all.", "Takvâ sahipleri herkesin önünde şereflendirilir."), ("The sight of it: a banner is seen from far off by those who are not under it.", "Görüntüsü: sancak, altında olmayanlarca da uzaktan görülür."))
T(YE, "s7", (3, 5), (0, 1), (2, 2), None, False, ("A man's state will be made known.", "Kişinin hâli bildirilir."), ("The loudness of it: no one can say he did not hear.", "Sesin yüksekliği: kimse duymadım diyemez."))

T(IL, "s3", (0, 0), (2, 2), None, None, False, ("Knowledge brings a man up.", "İlim insanı yetiştirir."), ("The debt and the kinship: one is a son of what one learned.", "Borç ve yakınlık: insan öğrendiğinin oğludur."), rules=("baligh",), group="parents", note="the next words go beyond the likeness: «no, it mends better than a father»")
T(IL, "s4", (0, 0), (2, 2), None, None, False, ("Godfear guards a man.", "Takvâ insanı korur."), ("The warmth: being held, not only being kept.", "Sıcaklık: yalnız korunmak değil, kucaklanmak."), rules=("baligh",), group="parents", note="the next words go beyond the likeness: «no, she presses closer to the breast»")
I(IL, "s5", "tamthiliyya", (4, 6), ("one on foot who grips a rider's stirrup-loop and goes wherever he goes", "bir süvarinin üzengisine yapışıp nereye giderse giden yaya"), ("one who holds to knowledge and godfear and does not leave them", "ilme ve takvâya sarılıp onları bırakmayan"), (6, 6), ("Hold on to the two always.", "İkisine daima sarıl."), ("That they lead and you follow, and that letting go means being left behind.", "Onların önde, senin arkada olduğun; bırakmanın yolda kalmak olduğu."), rules=("murakkab",), note="qarīna: the pronoun «هِمَا», which goes back to knowledge and godfear, which have no stirrup")
I(IL, "s6", "tasrihiyya", (0, 0), ("giving to drink", "içirmek, sulamak"), ("giving in plenty", "bol bol vermek"), (2, 2), ("God will give you plenty.", "Allah sana bol nimet verir."), ("Thirst and its end; that it comes from above and is not earned by the ground.", "Susuzluk ve bitişi; yukarıdan geldiği, toprağın kazancı olmadığı."), tarshih=(3, 3), rules=("tabaiyya", "radd"), note="in a verb (tabaʿiyya); the qarīna is the object: favour is not a drink («قتل البخل …», the rule's own example). Al-Sakkākī would take it back to makniyya: the favour likened to rain, «gives to drink» its sign")
for a, b, c, en, tr in ((2, 1, 4, "Some weapons are too much for the one who carries them.", "Bazı silahlar taşıyanına fazladır."), (7, 6, 9, "Some words do harm to the one who speaks them.", "Bazı sözler söyleyenine zarar verir.")):
    I(IL, "s7", "tasrihiyya", (a, a), ("speaking", "konuşmak"), ("showing by its state (that it should be left)", "hâliyle göstermek (bırakılması gerektiğini)"), (b, b), (en, tr), ("The warning voice: the thing itself begs to be let go.", "Uyaran ses: şeyin kendisi bırakılmak için yalvarır."), rules=("tabaiyya", "radd"), note="in a verb (tabaʿiyya); the qarīna is the doer, which does not speak. Al-Sakkākī would take it back to makniyya: the weapon likened to a man who speaks, «says» its sign")
T(IL, "s8", (0, 1), (2, 3), (2, 2), None, True, ("One who acts needs knowledge.", "Amel edene ilim gerekir."), ("What for: a wall can be built without a line, and it will lean.", "Ne için: ip olmadan da duvar örülür ama eğri olur."), group="line-and-rope")
T(IL, "s8", (4, 5), (6, 7), (6, 6), None, True, ("One who knows must act.", "Bilen amel etmelidir."), ("That the water is there and still no one drinks.", "Suyun orada olduğu ama yine kimsenin içemediği."), group="line-and-rope")
I(IL, "s9", "tasrihiyya", (2, 2), ("the builder's line", "duvarcının çırpı ipi"), ("knowledge", "ilim"), ("s8", 0, 3), ("Who has no knowledge acts wrongly.", "İlmi olmayan yanlış amel eder."), ("The leaning wall, which everyone can see.", "Herkesin görebildiği eğri duvar."), tarshih=(6, 6), rules=("murashshaha",), note="the line before it is the qarīna")
I(IL, "s10", "tasrihiyya", (2, 2), ("the rope of the well", "kuyunun ipi"), ("deeds", "amel"), ("s8", 4, 7), ("Who does not act gets no good of what he knows, he and those who depend on him.", "Amel etmeyen bildiğinden ne kendine ne ona bağlı olanlara fayda sağlar."), ("The thirst of the others: it is not only his own loss.", "Başkalarının susuzluğu: kayıp yalnız kendisinin değildir."), tarshih=(6, 6), rules=("murashshaha",), note="the line before it is the qarīna")

T(BI, "s1", (4, 4), (5, 13), None, None, True, ("Man is heedless of his danger because of a little pleasure.", "İnsan küçük bir lezzet yüzünden tehlikesinden gafildir."), ("The whole of the scene at one glance: the branches going, the snakes below, and the honey on the tongue.", "Bütün sahnenin bir bakışta görülmesi: kemirilen dallar, alttaki yılanlar ve dildeki bal."), group="well", note="the image runs on to the end of the first chapter; «مَثَلُهُ مَثَلُ …» without the kāf. The second chapter gives the sides one by one, in the author's words")
T(BI, "s1", (2, 2), (1, 1), (0, 0), None, False, wasf=("mushabbah", (3, 7)), plain=("This world is full of harm.", "Dünya âfetlerle doludur."), lost=("That one is already in it and cannot simply step out.", "İnsanın zaten içinde olduğu ve kolayca çıkamadığı."), ch=2, author=(0, 7), rules=("verb",), group="well")
T(BI, "s2", (3, 7), (1, 2), (0, 0), None, False, ("The body can sicken at any time.", "Beden her an hastalanabilir."), ("That a man stands on what may kill him.", "İnsanın kendisini öldürebilecek şeyin üzerinde durduğu."), ch=2, author=(0, 7), rules=("verb",), group="well")
T(BI, "s3", (0, 0), (6, 9), (6, 6), None, False, ("When one of the humours is stirred up it can kill.", "Hıltlardan biri kabarınca öldürebilir."), ("The speed: one bite.", "Hızı: tek bir ısırık."), ch=2, group="well", note="the likened is the pronoun «هَا» (the humours)")
T(BI, "s4", (4, 5), (1, 3), (0, 0), None, False, wasf=("mushabbah", (8, 11)), plain=("Time passes and life grows shorter.", "Zaman geçer, ömür kısalır."), lost=("The small sound of gnawing that never stops, black and white by turns.", "Hiç durmayan küçük kemirme sesi, sırayla siyah ve beyaz."), ch=2, author=(0, 11), rules=("verb",), group="well")
T(BI, "s5", (2, 2), (1, 1), (0, 0), None, False, wasf=("mushabbah", (4, 6)), plain=("Death is certain.", "Ölüm kesindir."), lost=("The open mouth that only has to wait.", "Yalnızca beklemesi yeten açık ağız."), ch=2, author=(0, 6), rules=("verb",), group="well")
T(BI, "s6", (2, 8), (1, 1), (0, 0), None, False, ("The pleasures of this world are few and distract.", "Dünya lezzetleri azdır ve oyalar."), ("That it really is sweet: the man is not a fool for liking it, only for forgetting the rest.", "Gerçekten tatlı olduğu: adam onu sevdiği için değil, gerisini unuttuğu için ahmaktır."), ch=2, author=(0, 8), rules=("verb",), group="well")

I(JU, "s3", "tasrihiyya", (3, 3), ("a cut in the flesh", "etteki kesik"), ("the pain a word leaves in the heart", "sözün kalpte bıraktığı acı"), (0, 0), ("What the tongue has said hurts for long.", "Dilin söylediği uzun süre acıtır."), ("The measure against axe and sword, which the lines before it set up: worse than both.", "Önceki satırlardaki balta ve kılıçla ölçü: ikisinden de beter."), tarshih=(4, 6), rules=("murashshaha",))
T(JU, "s5", (2, 3), (1, 1), (0, 0), None, False, ("Hurtful words stay in the heart.", "İncitici sözler kalpte kalır."), ("The point still sitting in the flesh after the shaft is gone.", "Ok gittikten sonra hâlâ ette duran uç."))
T(JU, "s8", (1, 1), (0, 0), None, None, False, ("A grudge does not end.", "Kin bitmez."), ("That it feeds on what is near it and burns the one who carries it.", "Yakınındakiyle beslendiği ve taşıyanı yaktığı."), rules=("idafa", "baligh"), note="the image is annexed to the thing likened: «the fire of grudge» = a grudge like fire; «does not die down» keeps up the image")
T(JU, "s9", (7, 9), (6, 6), None, None, False, ("You have made us hate you for good.", "Bizi kendinize ebediyen düşman ettiniz."), ("That someone planted it, and that it will grow and bear.", "Birinin onu diktiği, büyüyüp meyve vereceği."), rules=("idafa", "taswiya"), note="the image is annexed to the thing likened; «you have planted» (token 1) keeps up the image")

T(AM, "s1", (0, 2), (3, 5), (3, 3), None, False, ("Speech needs grammar.", "Söz nahve muhtaçtır."), ("That it is not one dish more but what makes the dish food.", "Fazladan bir yemek değil, yemeği yemek yapan şey olduğu."), author="asrar-nahw", rules=("asrar-nahw",), jur=True)
T(AM, "s2", (0, 1), (2, 2), (2, 2), (4, 4), False, ("This is a very clear proof.", "Bu çok açık bir delildir."), ("That one needs only eyes: no one argues about the sun.", "Yalnız göz gerektiği: güneş hakkında kimse tartışmaz."), author="asrar-hujja", rules=("asrar-hujja",), jur=True)
for b, w, en, tr, le, lt in ((1, 3, "His words run easily.", "Sözleri kolay akar.", "The swallowing: nothing sticks in the throat.", "Yutuş: boğaza takılan bir şey yoktur."), (4, 6, "His words are soft.", "Sözleri incedir.", "The touch on the skin.", "Tendeki dokunuş."), (7, 9, "His words are pleasant.", "Sözleri hoştur.", "The wish for more.", "Daha fazlasını isteme.")):
    T(AM, "s3", (0, 0), (b, b), (b, b), (w, w), False, (en, tr), (le, lt), author="asrar-alfaz", rules=("asrar-alfaz", "jam"), jur=True, group="words")
T(AM, "s4", (0, 0), (1, 1), (1, 1), None, False, ("Zayd is brave.", "Zeyd cesurdur."), ("The whole beast at once: not courage alone but what others feel before it.", "Hayvanın tamamı birden: yalnız cesaret değil, karşısındakinin duyduğu da."), author="asrar-sarih", rules=("asrar-sarih",))
T(AM, "s5", (0, 1), (2, 2), (2, 2), (4, 4), False, ("Everyone knows this news.", "Bu haberi herkes bilir."), ("That no one had to be told.", "Kimseye söylemenin gerekmediği."), author="asrar-sarih", rules=("asrar-sarih",))
T(AM, "s6", (1, 1), (2, 2), (2, 2), (4, 4), False, ("His judgement is decisive.", "Görüşü kesindir."), ("The one stroke: what it meets is divided.", "Tek darbe: karşılaştığı şey ikiye ayrılır."), author="asrar-sarih", rules=("asrar-sarih",))
for i, en, tr, le, lt in ((0, "He is brave.", "O cesurdur.", "The beast one steps back from.", "Karşısında geri çekilinen hayvan."), (2, "He is high and known to all.", "O yücedir, herkesçe bilinir.", "That others are seen by his light.", "Başkalarının onun ışığıyla göründüğü."), (4, "He gives much.", "O çok verir.", "That taking from it does not lessen it.", "Ondan almanın onu eksiltmediği.")):
    T(AM, "s7", (i, i), (i + 1, i + 1), (i + 1, i + 1), None, False, (en, tr), (le, lt), author="asrar-marifa", rules=("asrar-marifa",))
for z, bs in ((0, (1, 2, 3)), (4, (5, 6, 7, 8))):
    for b in bs:
        T(AM, "s8", (z, z), (b, b), None, None, False, ("Zayd is brave, high, fair of face, generous.", "Zeyd cesur, yüce, güzel yüzlü, cömerttir."), ("The claim: the kāf keeps the two apart, without it he is the thing itself.", "İddia: kâf ikisini ayrı tutar, o olmayınca kişi o şeyin kendisidir."), author="asrar-tashbih", rules=("asrar-hadhf", "asrar-tashbih", "baligh", "jam"), group="definite" if z == 0 else "indefinite")
# ---- build ---------------------------------------------------------------------------------------------------------------------
SENT, LEVEL = {}, {}
def sent(story, ch, s):
    k = (story, ch)
    if k not in SENT:
        SENT[k] = {x["id"]: x for x in json.loads((ROOT / f"content/samples/{story}/chapters/{ch}.json").read_text(encoding="utf-8"))["sentences"]}
        LEVEL[story] = json.loads((ROOT / f"content/samples/{story}/manifest.json").read_text(encoding="utf-8"))["level"]
    return SENT[k][s]
def span(r, v):
    if v is None: return None
    s, a, b = v if len(v) == 3 else (r["s"],) + tuple(v)
    t = sent(r["story"], r["ch"], s)["tokens"]; assert 0 <= a <= b < len(t), (r["story"], s, v)
    return {"sentence": s, "from": a, "to": b, "ar": " ".join(x["surface"]["full"] for x in t[a:b + 1])}
L2 = lambda p: {"en": p[0], "tr": p[1]}
def build(rules):
    out, n = [], {}
    for r in R:
        n[r["story"]] = n.get(r["story"], 0) + 1
        o = {"id": f"{r['story'][6:]}-{n[r['story']]:02d}", "story": r["story"], "chapter": r["ch"], "sentence": r["s"], "kind": r["kind"]}
        sent(r["story"], r["ch"], r["s"]); o["level"] = LEVEL[r["story"]]
        if r["group"] if "group" in r else None: o["group"] = r["group"]
        if r["kind"] == "tashbih":
            o.update(mushabbah=span(r, r["m"]), mushabbah_bihi=span(r, r["b"]), adat=span(r, r["adat"]), wajh=span(r, r["wajh"]))
            if o["adat"] and r["adat"] == r["b"] or (o["adat"] and o["adat"]["from"] == o["mushabbah_bihi"]["from"] and o["adat"]["sentence"] == o["mushabbah_bihi"]["sentence"]):
                w = o["adat"]["ar"]; i = w.index("كَ"); o["adat"].update(ar="كَ", inside=w, at=i)       # the kāf is written onto the word: the letter inside it
            o["type"] = {"adat": "mursal" if r["adat"] else "muakkad", "wajh": "mufassal" if r["wajh"] else "mujmal", "tamthili": r["tam"], "baligh": not r["adat"] and not r["wajh"]}
            if r["wasf"]: o["wasf"] = {"of": r["wasf"][0], **span(r, r["wasf"][1])}
            if r["jur"]: o["type"]["tamthil_by_jurjani"] = True
            ks = [o["type"]["adat"], o["type"]["wajh"]] + (["tamthil"] if r["tam"] else []) + (["tools"] if r["adat"] else []) + (["wasf"] + (["wasf-mushabbah"] if r["wasf"][0] == "mushabbah" else []) if r["wasf"] else []) + r["rules"]
        else:
            tab = "tabaiyya" in r["rules"]
            o.update(lafz=span(r, r["lafz"]), mustaar_minhu=L2(r["minhu"]), mustaar_lahu=L2(r["lahu"]), qarina=span(r, r["qarina"]))
            if r["tarshih"]: o["tarshih"] = span(r, r["tarshih"])
            o["type"] = {"istiara": r["sort"], "tabaiyya": tab, "murashshaha": bool(r["tarshih"])}
            ks = (["istiara", "qarina"] if r["sort"] == "tasrihiyya" else []) + r["rules"] + (["murashshaha"] if r["tarshih"] and "murashshaha" not in r["rules"] else [])
        o["plain"], o["lost"] = L2(r["plain"]), L2(r["lost"])
        a = r.get("author")
        o["label_by"] = "author" if a else "ours"
        if a: o["author_words"] = rules[a]["ar"] if isinstance(a, str) else span(r, a)["ar"]
        o["by"] = {"rule": "book", "sides": "author" if a else "us", "type": "us", "plain": "us", "lost": "us"}
        o["rule"] = list(dict.fromkeys(ks))
        if r["note"]: o["note"] = r["note"]
        o["review"] = "pending-scholarly-review"; out.append(o)
    return {"wave": "v379-STO", "note": "The likenesses of the seven packages bayan-*, for the course in balāgha. «rule» names the ruling sentences in «rules»: the BOOK's words. What a passage's two sides, its particle and its point are is judged by US («by.sides»: us), unless its author says so himself (author; his words in «author_words»). «plain» and «lost» are ours. adat null = dropped, wajh null = not spoken; «wasf» = words that describe ONE side only (bihi = the image), which the books count under mujmal and not as the point. Spans: token numbers from 0, both ends inside. For the course only: never in a measure, never in training.",
            "left": ["bayan-yawm-al-id s4 «وَعَلَى هَذَا أَحْوَالُ النَّاسِ …»: it sums up the likeness of s3 and names no new side", "bayan-al-ilm-wa-al-amal s5 «حِرْزِهِمَا»: a stronghold annexed to the two may be the image itself or what belongs to them; not decided", "bayan-jurh-al-lisan s1–2 (axe, sword) and s6–7 (fire, poison, grief): no likeness is stated, they stand as the measure for what follows"],
            "rules": rules, "records": out}
if __name__ == "__main__":
    old = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    rules = pull(sys.argv[sys.argv.index("--rules") + 1]) if "--rules" in sys.argv else old["rules"]
    new = build(rules); txt = json.dumps(new, ensure_ascii=False, indent=1) + "\n"
    if "--check" in sys.argv: sys.exit(0 if txt == OUT.read_text(encoding="utf-8") else "bayan-passages-379.json is not what the tool builds")
    OUT.write_text(txt, encoding="utf-8")
    c = {}
    for o in new["records"]: k = (o["story"], o["kind"]); c[k] = c.get(k, 0) + 1
    print(len(new["records"]), c)
