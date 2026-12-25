#!/usr/bin/env python3
"""content/masala_map.json — the «masʾala map» of each worship chapter (v376-FQH): the book's OWN division as a flat tree, every entry pointing at the
words of the story it stands on. The words are written here once, and resolved to token places; `--check` fails when the file is stale or when a word
is no longer in the story. No ruling is added: `kind` is the word the TEXT uses (KINDS names it), «hukm» where it only says what is done.

  node = {id, up, kind, at: [chapter, sentence id, first token, last token], en, tr[, by: {en, tr}]}   — depth ≤ 3, ≤ 8 under one node, ≤ 8 tokens
Run: python3 tools/authoring/build_masala_map.py [--check]
"""
import json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; OUT = ROOT / "content/masala_map.json"
bare = lambda w: re.sub(r"[^ء-ي]", "", re.sub("[ً-ْٰـ]", "", w))
# kind: (ar, en, tr, the words of the text that give it — one stands in the node's sentence or its parents')
KINDS = {
 "fard": ("فَرْضٌ", "obligatory (farḍ)", "farz", "فرض فرائض المفروض فرضها"), "sunna": ("سُنَّةٌ", "sunna", "sünnet", "سنن سنة"), "mustahabb": ("مُسْتَحَبٌّ", "recommended", "müstehap", "يستحب مستحبة"),
 "naqid": ("نَاقِضٌ", "what breaks it", "bozan şey", "ينقض ينقضه"), "waqt": ("وَقْتٌ", "time", "vakit", "وقت وقتها"), "jaiz": ("جَائِزٌ", "allowed, valid", "caiz", "يجوز جاز"), "la-yajuz": ("لَا يَجُوزُ إِلَّا بِهِ", "not valid without it", "onsuz caiz değil", "يجوز"),
 "hukm": ("الْحُكْمُ", "what is done", "ne yapılır", ""),
}
AH = {"en": "Abū Ḥanīfa", "tr": "Ebû Hanîfe"}; AHM = {"en": "Abū Ḥanīfa, Muḥammad", "tr": "Ebû Hanîfe, Muhammed"}; AY = {"en": "Abū Yūsuf", "tr": "Ebû Yûsuf"}; AYM = {"en": "Abū Yūsuf, Muḥammad", "tr": "Ebû Yûsuf, Muhammed"}
# (depth, kind, chapter, sentence, words, en, tr[, by])
MAPS = {
 "kitab-al-wudu": (("الْوُضُوءُ", "The ablution", "Abdest"), [
  (1, "fard", 1, 1, "ففرض الطهارة", "What is obligatory", "Farzları"),
  (2, "fard", 1, 1, "غسل الأعضاء الثلاثة", "Washing the three limbs", "Üç uzvu yıkamak"),
  (3, "fard", 1, 2, "والمرفقان والكعبان يدخلان في الغسل", "Elbows and ankles included", "Dirsek ve topuklar dahil"),
  (2, "fard", 1, 1, "ومسح الرأس", "Wiping the head", "Başı meshetmek"),
  (3, "fard", 1, 3, "مقدار الناصية", "As much as the forelock", "Perçem kadar"),
  (1, "sunna", 2, 1, "وسنن الطهارة", "What is sunna", "Sünnetleri"),
  (2, "sunna", 2, 1, "غسل اليدين", "Washing the hands first", "Önce elleri yıkamak"),
  (2, "sunna", 2, 2, "وتسمية الله تعالى", "Naming Allah", "Besmele"),
  (2, "sunna", 2, 2, "والسواك", "Cleaning the teeth", "Misvak"),
  (2, "sunna", 2, 2, "والمضمضة", "Rinsing the mouth", "Ağza su vermek"),
  (2, "sunna", 2, 2, "والاستنشاق", "Water into the nose", "Buruna su çekmek"),
  (2, "sunna", 2, 3, "ومسح الأذنين", "Wiping the ears", "Kulakları meshetmek"),
  (2, "sunna", 2, 3, "وتخليل اللحية والأصابع", "Fingers through beard and fingers", "Sakal ve parmakları hilâllemek"),
  (2, "sunna", 2, 3, "وتكرار الغسل إلى الثلاث", "Washing three times", "Üç kez yıkamak"),
  (1, "mustahabb", 2, 4, "ويستحب للمتوضئ", "What is recommended", "Müstehapları"),
  (2, "mustahabb", 2, 4, "أن ينوي الطهارة", "Intending purification", "Taharete niyet"),
  (2, "mustahabb", 2, 4, "ويستوعب رأسه بالمسح", "Wiping the whole head", "Başın tamamını meshetmek"),
  (2, "mustahabb", 2, 4, "ويرتب الوضوء", "Keeping the order", "Sırayı gözetmek"),
  (3, "mustahabb", 2, 5, "بما بدأ الله تعالى بذكره", "As Allah named them", "Allah'ın zikrettiği sırayla"),
  (3, "mustahabb", 2, 5, "وبالميامن", "Right side first", "Önce sağ taraf")]),
 "kitab-al-tayammum": (("التَّيَمُّمُ", "Tayammum", "Teyemmüm"), [
  (1, "hukm", 1, 1, "والتيمم ضربتان", "Two strokes", "İki vuruş"),
  (2, "hukm", 1, 1, "يمسح بإحداهما وجهه", "One for the face", "Biri yüze"),
  (2, "hukm", 1, 1, "وبالأخرى يديه إلى المرفقين", "One for the arms", "Biri kollara"),
  (1, "fard", 2, 4, "والنية فرض في التيمم", "Intention is obligatory", "Niyet farzdır"),
  (1, "jaiz", 2, 1, "ويجوز التيمم", "With what it is valid", "Ne ile caizdir"),
  (2, "jaiz", 2, 1, "بكل ما كان من جنس الأرض", "Anything of the earth's kind", "Yer cinsinden her şeyle", AHM),
  (2, "jaiz", 2, 3, "إلا بالتراب والرمل خاصة", "Only soil and sand", "Yalnız toprak ve kumla", AY),
  (1, "la-yajuz", 3, 3, "إلا بصعيد طاهر", "Only with clean earth", "Ancak temiz toprakla"),
  (1, "naqid", 3, 1, "وينقض التيمم", "What breaks it", "Onu bozanlar"),
  (2, "naqid", 3, 1, "كل شيء ينقض الوضوء", "All that breaks the ablution", "Abdesti bozan her şey"),
  (2, "naqid", 3, 2, "رؤية الماء إذا قدر على استعماله", "Seeing water one can use", "Kullanabileceği suyu görmek"),
  (1, "mustahabb", 3, 4, "ويستحب لمن لا يجد الماء", "If one hopes for water", "Su bulmayı umana"),
  (2, "mustahabb", 3, 4, "أن يؤخر الصلاة إلى آخر الوقت", "Waiting to the end of the time", "Vaktin sonuna bırakmak"),
  (1, "hukm", 3, 6, "ما شاء من الفرائض والنوافل", "Any prayer he wishes with it", "Onunla dilediği namaz")]),
 "kitab-al-salat-al-mawaqit": (("أَوْقَاتُ الصَّلَاةِ", "The times of prayer", "Namaz vakitleri"), [
  (1, "waqt", 1, 1, "أول وقت الصبح", "Dawn prayer", "Sabah"),
  (2, "waqt", 1, 1, "إذا طلع الفجر الثاني", "From the second dawn", "İkinci fecirden"),
  (2, "waqt", 1, 2, "ما لم تطلع الشمس", "Until the sun rises", "Güneş doğana dek"),
  (1, "waqt", 1, 3, "وأول وقت الظهر", "Noon prayer", "Öğle"),
  (2, "waqt", 1, 3, "إذا زالت الشمس", "From the sun's decline", "Güneş meyledince"),
  (2, "waqt", 1, 4, "إذا صار ظل كل شيء مثليه", "Until the shadow is twice", "Gölge iki kat olana dek", AH),
  (2, "waqt", 1, 5, "إذا صار ظل كل شيء مثله", "Until the shadow is once", "Gölge bir kat olana dek", AYM),
  (1, "waqt", 2, 1, "وأول وقت العصر", "Afternoon prayer", "İkindi"),
  (2, "waqt", 2, 1, "إذا خرج وقت الظهر", "From the end of noon", "Öğle çıkınca"),
  (2, "waqt", 2, 1, "ما لم تغرب الشمس", "Until sunset", "Güneş batana dek"),
  (1, "waqt", 2, 2, "وأول وقت المغرب", "Sunset prayer", "Akşam"),
  (2, "waqt", 2, 2, "إذا غربت الشمس", "From sunset", "Güneş batınca"),
  (2, "waqt", 2, 2, "ما لم يغب الشفق", "Until the glow is gone", "Şafak kaybolana dek"),
  (3, "waqt", 2, 3, "وهو البياض", "The glow is the whiteness", "Şafak, aydınlıktır", AH),
  (3, "waqt", 2, 4, "هو الحمرة", "The glow is the redness", "Şafak, kızıllıktır", AYM),
  (1, "waqt", 2, 5, "وأول وقت العشاء", "Night prayer", "Yatsı"),
  (2, "waqt", 2, 5, "إذا غاب الشفق", "From the end of the glow", "Şafak kaybolunca"),
  (2, "waqt", 2, 5, "ما لم يطلع الفجر", "Until dawn", "Fecir doğana dek"),
  (1, "waqt", 2, 6, "وأول وقت الوتر", "Witr", "Vitir"),
  (2, "waqt", 2, 6, "بعد العشاء", "After the night prayer", "Yatsıdan sonra"),
  (2, "waqt", 2, 6, "ما لم يطلع الفجر", "Until dawn", "Fecir doğana dek"),
  (1, "mustahabb", 3, 1, "ويستحب", "Best time for each", "Müstehap vakitler"),
  (2, "mustahabb", 3, 1, "الإسفار بالفجر", "Dawn: when it is light", "Sabah: aydınlanınca"),
  (2, "mustahabb", 3, 1, "والإبراد بالظهر في الصيف", "Noon in summer: when cool", "Yazın öğle: serinleyince"),
  (2, "mustahabb", 3, 1, "وتقديمها في الشتاء", "Noon in winter: early", "Kışın öğle: erken"),
  (2, "mustahabb", 3, 2, "وتأخير العصر ما لم تتغير الشمس", "Afternoon: late", "İkindi: geç"),
  (2, "mustahabb", 3, 2, "وتعجيل المغرب", "Sunset: at once", "Akşam: hemen"),
  (2, "mustahabb", 3, 2, "وتأخير العشاء إلى ما قبل ثلث الليل", "Night: before a third of it", "Yatsı: gecenin üçte birinden önce"),
  (2, "mustahabb", 3, 3, "أن يؤخر الوتر إلى آخر الليل", "Witr: the end of the night", "Vitir: gecenin sonu"),
  (3, "hukm", 3, 4, "أوتر قبل النوم", "Before sleep if unsure of waking", "Uyanacağına güvenmezse uykudan önce")]),
 "kitab-al-salat-al-shurut": (("الْقِبْلَةُ وَفَرَائِضُ الصَّلَاةِ", "The qibla and the parts of prayer", "Kıble ve namazın farzları"), [
  (1, "hukm", 1, 1, "وينوي الصلاة التي يدخل فيها", "Intending the prayer", "Namaza niyet"),
  (2, "hukm", 1, 1, "لا يفصل بينها وبين التحريمة بعمل", "No act before the takbīr", "Tekbirle arasında iş olmaz"),
  (1, "hukm", 1, 2, "ويستقبل القبلة", "Facing the qibla", "Kıbleye yönelmek"),
  (2, "hukm", 1, 2, "إلا أن يكون خائفا", "Except one in fear", "Korku hâlinde olan hariç"),
  (3, "hukm", 1, 2, "فيصلي إلى أي جهة قدر", "He prays where he can", "Gücü yettiği yöne kılar"),
  (2, "hukm", 2, 1, "فإن اشتبهت عليه القبلة", "If he cannot tell it", "Kıbleyi ayırt edemezse"),
  (3, "hukm", 2, 1, "اجتهد وصلى", "He works it out and prays", "Araştırır ve kılar"),
  (3, "hukm", 2, 2, "فلا إعادة عليه", "Wrong, told later: no repeat", "Sonra öğrenirse iade yok"),
  (3, "hukm", 2, 3, "استدار إلى القبلة وبنى عليها", "Told during it: he turns", "Namazda öğrenirse döner"),
  (1, "fard", 3, 1, "فرائض الصلاة ستة", "The six obligatory parts", "Altı farz"),
  (2, "fard", 3, 1, "التحريمة", "The opening takbīr", "İftitah tekbiri"),
  (2, "fard", 3, 1, "والقيام", "Standing", "Kıyam"),
  (2, "fard", 3, 1, "والقراءة", "Reciting", "Kıraat"),
  (2, "fard", 3, 1, "والركوع", "Bowing", "Rükû"),
  (2, "fard", 3, 1, "والسجود", "Prostrating", "Secde"),
  (2, "fard", 3, 1, "والقعدة الأخيرة مقدار التشهد", "The last sitting", "Son oturuş"),
  (1, "sunna", 3, 2, "وما زاد على ذلك فهو سنة", "What is beyond that", "Bundan fazlası")]),
 "kitab-al-zakat": (("الزَّكَاةُ", "Zakat", "Zekât"), [
  (1, "hukm", 1, 1, "ومن كان عليه دين", "Zakat and debt", "Zekât ve borç"),
  (2, "hukm", 1, 1, "فلا زكاة عليه", "Debt takes in all: none due", "Borç malı kuşatırsa gerekmez"),
  (2, "hukm", 1, 2, "زكى الفاضل إذا بلغ نصابا", "Else on what is left over", "Değilse artanın zekâtı"),
  (1, "la-yajuz", 2, 1, "ولا يجوز أداء الزكاة إلا بنية", "Only with intention", "Ancak niyetle"),
  (2, "la-yajuz", 2, 1, "مقارنة للأداء", "While paying it", "Öderken"),
  (2, "la-yajuz", 2, 1, "مقارنة لعزل مقدار الواجب", "Or while setting it apart", "Ya da ayırırken"),
  (1, "fard", 2, 2, "سقط فرضها عنه", "All given away: no longer due", "Tamamını verenden düşer"),
  (1, "hukm", 3, 1, "ليس فيما دون مائتي درهم صدقة", "Silver under 200: none", "200'den az gümüş: yok"),
  (1, "hukm", 3, 2, "ففيها خمسة دراهم", "Silver, 200: five dirhams", "200 dirhem gümüş: beş"),
  (1, "hukm", 3, 3, "ولا شيء في الزيادة", "What is over 200", "200'den fazlası"),
  (2, "hukm", 3, 4, "في كل أربعين درهما درهم", "One in each forty", "Her kırkta bir"),
  (2, "hukm", 3, 5, "فزكاته بحسابه", "In proportion", "Kendi oranında", AYM)]),
 "kitab-al-sawm-al-udhr": (("مَنْ يُفْطِرُ فِي رَمَضَانَ؟", "Who may leave the fast?", "Kim oruç tutmayabilir?"), [
  (1, "hukm", 1, 1, "ومن كان مريضا في رمضان", "The sick man", "Hasta"),
  (2, "hukm", 1, 1, "أفطر وقضى", "Does not fast, makes it up", "Tutmaz, kaza eder"),
  (1, "hukm", 1, 2, "وإن كان مسافرا", "The traveller", "Yolcu"),
  (2, "hukm", 1, 2, "فصومه أفضل", "Unharmed: fasting is better", "Zarar görmezse tutması efdal"),
  (2, "jaiz", 1, 2, "وإن أفطر وقضى جاز", "Not fasting is allowed", "Tutmaması caiz"),
  (1, "hukm", 1, 3, "وإن مات المريض أو المسافر", "If one of them dies", "Ölürlerse"),
  (2, "hukm", 1, 3, "لم يلزمهما القضاء", "Still excused: nothing due", "Hâlleri sürüyorsa gerekmez"),
  (2, "hukm", 1, 4, "لزمهما القضاء بقدر الصحة والإقامة", "After it: by the days they had", "Sonrasında: o günler kadar"),
  (1, "hukm", 2, 1, "وقضاء رمضان", "Making up the days", "Kaza"),
  (2, "hukm", 2, 1, "إن شاء فرقه", "On separate days", "Ayrı ayrı"),
  (2, "hukm", 2, 1, "وإن شاء تابعه", "Or day after day", "Ya da peş peşe"),
  (2, "hukm", 2, 2, "وقضى الأول بعده", "Late: after the next Ramaḍān", "Gecikirse sonraki ramazandan sonra"),
  (1, "hukm", 3, 1, "والحامل والمرضع", "Pregnant and nursing mothers", "Hamile ve emziren"),
  (2, "hukm", 3, 1, "أفطرتا وقضتا ولا فدية عليهما", "Make it up, no fidya", "Kaza eder, fidye yok"),
  (1, "hukm", 3, 2, "والشيخ الفاني", "The very old man", "Çok yaşlı kimse"),
  (2, "hukm", 3, 2, "يفطر ويطعم لكل يوم مسكينا", "Feeds one poor man a day", "Her gün bir yoksul doyurur")]),
 "kitab-al-salat-al-marid": (("صَلَاةُ الْمَرِيضِ", "The prayer of the sick", "Hastanın namazı"), [
  (1, "hukm", 1, 1, "إذا تعذر على المريض القيام", "If he cannot stand", "Ayakta duramazsa"),
  (2, "hukm", 1, 1, "صلى قاعدا يركع ويسجد", "He sits, bows and prostrates", "Oturur, rükû ve secde eder"),
  (1, "hukm", 1, 2, "فإن لم يستطع الركوع والسجود", "If he cannot bow and prostrate", "Rükû ve secde edemezse"),
  (2, "hukm", 1, 2, "أومأ إيماء برأسه", "He nods with his head", "Başıyla îmâ eder"),
  (3, "hukm", 1, 2, "وجعل السجود أخفض من الركوع", "Prostration lower than bowing", "Secde rükûdan alçak"),
  (3, "hukm", 1, 3, "ولا يرفع إلى وجهه شيئا", "Lifts nothing to his face", "Yüzüne bir şey kaldırmaz"),
  (2, "hukm", 2, 4, "لم يلزمه القيام", "Then standing is not binding", "O zaman kıyam gerekmez"),
  (3, "jaiz", 2, 5, "وجاز أن يصلي قاعدا يومئ إيماء", "He may sit and nod", "Oturup îmâ edebilir"),
  (1, "hukm", 2, 1, "فإن لم يستطع القعود", "If he cannot sit", "Oturamazsa"),
  (2, "hukm", 2, 1, "استلقى على ظهره", "He lies on his back", "Sırtüstü yatar"),
  (3, "hukm", 2, 1, "وجعل رجليه إلى القبلة", "Feet towards the qibla", "Ayakları kıbleye doğru"),
  (3, "hukm", 2, 1, "وأومأ بالركوع والسجود", "Nods for both", "İkisi için îmâ eder"),
  (2, "jaiz", 2, 2, "وإن استلقى على جنبه ووجهه إلى القبلة", "Or on his side, facing it", "Ya da yanı üzere, kıbleye dönük"),
  (1, "hukm", 2, 3, "فإن لم يستطع الإيماء برأسه", "If he cannot nod", "Îmâ da edemezse"),
  (2, "hukm", 2, 3, "أخر الصلاة", "He delays the prayer", "Namazı erteler"),
  (2, "hukm", 2, 3, "ولا يومئ بعينيه", "Not with eyes, heart or eyebrows", "Göz, kalp ve kaşla îmâ olmaz"),
  (1, "hukm", 3, 1, "ثم حدث به مرض", "Falls ill during the prayer", "Namazda hastalanırsa"),
  (2, "hukm", 3, 1, "أتمها قاعدا يركع ويسجد", "He completes it sitting", "Oturarak tamamlar"),
  (2, "hukm", 3, 2, "أو يومئ", "Or nodding", "Ya da îmâ ile"),
  (2, "hukm", 3, 2, "أو مستلقيا", "Or lying down", "Ya da yatarak"),
  (1, "hukm", 3, 3, "ثم قدر على الركوع والسجود", "Gets better while nodding", "Îmâ ederken iyileşirse"),
  (2, "hukm", 3, 3, "استأنف الصلاة", "He begins it anew", "Yeniden başlar"),
  (1, "hukm", 3, 4, "ومن أغمي عليه", "If he fainted", "Bayılırsa"),
  (2, "hukm", 3, 4, "خمس صلوات فما دونها قضاها", "Five prayers or fewer: made up", "Beş vakit ve azı: kaza"),
  (2, "hukm", 3, 5, "أكثر من ذلك لم يقض", "More than that: not made up", "Bundan fazlası: kaza yok")]),
}
def build():
    out = {"v": 1, "note": {"ar": "تَقْسِيمُ الْكِتَابِ نَفْسِهِ (الْقُدُورِيُّ) — وَلَيْسَ فَتْوَى.", "en": "The book's own division, al-Qudūrī — not a fatwa.", "tr": "Kitabın kendi taksimi, Kudûrî — fetva değildir."},
           "kinds": {k: {"ar": v[0], "en": v[1], "tr": v[2]} for k, v in KINDS.items()}, "maps": {}}
    bad = []
    for slug, (title, rows) in MAPS.items():
        S = {}
        for f in (ROOT / "content/samples" / slug / "chapters").glob("*.json"):
            for i, s in enumerate(json.loads(f.read_text(encoding="utf-8"))["sentences"], 1): S[(int(f.stem), i)] = (s["id"], [bare(t["surface"]["full"]) for t in s["tokens"]])
        nodes, stack, seen = [], [], set()
        for n, r in enumerate(rows, 1):
            d, kind, ch, si, words, en, tr = r[:7]; w = [bare(x) for x in words.split()]
            if (ch, si) not in S: bad.append(f"{slug}: no sentence {ch}:{si}"); continue
            sid, T = S[(ch, si)]; at = [i for i in range(len(T)) if T[i:i + len(w)] == w and (sid, ch, i) not in seen]
            if not at: bad.append(f"{slug} {ch}:{si}: «{words}» is not in the sentence"); continue
            if len(w) > 8 or len(en) > 40 or len(tr) > 40 or d > 3 or d > len(stack) + 1: bad.append(f"{slug}: {en}: too long or too deep")
            stack = stack[:d - 1]; anc = [x for x in stack]
            ev = KINDS[kind][3].split()
            if ev and not any(re.fullmatch("[وف]?" + e, t) for e in ev for t in [*T, *(t for a in anc for t in a[1])]): bad.append(f"{slug}: {en}: no word of the text says «{kind}»")
            node = {"id": f"n{n}", "up": stack[-1][0] if stack else None, "kind": kind, "at": [ch, sid, at[0], at[0] + len(w) - 1], "en": en, "tr": tr}
            if len(r) > 7: node["by"] = r[7]
            seen.add((sid, ch, at[0])); nodes.append(node); stack.append((node["id"], T))
        for up in {x["up"] for x in nodes}:
            kids = [x["at"] for x in nodes if x["up"] == up]
            if len(kids) > 8: bad.append(f"{slug}: {len(kids)} under {up}")
            for i, a in enumerate(kids):
                for b in kids[i + 1:]:
                    if a[:2] == b[:2] and a[2] <= b[3] and b[2] <= a[3]: bad.append(f"{slug}: {a} and {b} overlap")
        out["maps"][slug] = {"title": dict(zip(("ar", "en", "tr"), title)), "nodes": nodes}
    return out, bad
if __name__ == "__main__":
    out, bad = build(); txt = json.dumps(out, ensure_ascii=False, indent=1) + "\n"
    if bad: sys.exit("\n".join(bad))
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != txt: sys.exit("content/masala_map.json is stale: run tools/authoring/build_masala_map.py")
        print("OK — masʾala map:", len(out["maps"]), "chapters,", sum(len(m["nodes"]) for m in out["maps"].values()), "entries, every one on its own words")
    else:
        OUT.write_text(txt, encoding="utf-8"); print({k: len(m["nodes"]) for k, m in out["maps"].items()}, len(txt.encode()), "bytes")
