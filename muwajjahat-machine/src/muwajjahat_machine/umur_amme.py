"""al-Umūr al-ʿĀmma: the general questions of being, argued as checkable syllogisms.

Every argument is a qiyās that the engine evaluates and the independent checker examines.
Every claim carries a source status (corpus.SOURCE_STATUS). Two rules hold for the content:

* words in quotation come only from data/kalam_quotes.json, which was copied from page-numbered texts;
* the modality given to a premise is this program's formalisation, never the author's own label.
"""

from __future__ import annotations

import json
from functools import lru_cache
from typing import Any

from .analytics import DEFAULT_DATA_DIR
from .corpus import SOURCE_STATUS
from .independent_audit import check_mood
from .modalities import get_modality
from .propositions import Form, Proposition
from .syllogism import Figure, QiyasEngine, Syllogism

DEFAULT_QUOTES_PATH = DEFAULT_DATA_DIR / "kalam_quotes.json"
D, P, A1, MK = "daruriyya_mutlaqa", "daima_mutlaqa", "mutlaqa_amma", "mumkina_khassa"


def _t(tr: str, en: str, ar: str = "") -> dict[str, str]:
    return {"tr": tr, "en": en, **({"ar": ar} if ar else {})}


def _src(status: str, ref: str = "", quote: str = "") -> dict[str, str]:
    return {"status": status, "ref": ref, "quote": quote}


def _q(quote: str) -> dict[str, str]:
    return _src("quoted", quote=quote)


COMMON = _src("paraphrase", "Kelâm el kitaplarındaki yaygın anlatım; sayfa doğrulanmadı / common handbook account, page not verified")
MODERN = _src("modern")


def _hamli(id_: str, for_: str, figure: int, s: dict, m: dict, p: dict, minor: tuple[str, str], major: tuple[str, str],
           source: dict, note: dict | None = None) -> dict[str, Any]:
    return {"id": id_, "for": for_, "kind": "hamli", "figure": figure, "S": s, "M": m, "P": p,
            "minor_form": minor[0], "minor_modality": minor[1], "major_form": major[0], "major_modality": major[1],
            "source": source, "note": note}


def _istisnai(id_: str, for_: str, antecedent: dict, consequent: dict, step: str, conclusion: dict,
              source: dict, note: dict | None = None) -> dict[str, Any]:
    return {"id": id_, "for": for_, "kind": "istisnai", "antecedent": antecedent, "consequent": consequent,
            "step": step, "conclusion": conclusion, "source": source, "note": note}


def _obj(against: str, targets: str, text: dict, source: dict, reply: dict | None = None,
         reply_source: dict | None = None) -> dict[str, Any]:
    return {"against": against, "targets": targets, "text": text, "source": source, "reply": reply,
            "reply_source": reply_source}


CHAPTERS: tuple[dict[str, Any], ...] = (
    {"id": "wujud", "title": _t("Vücûd ve mâhiyet", "Existence and quiddity", "الوجود والماهية"),
     "books": "Tehzîb s. 19 · es-Sahâif s. 73–107"},
    {"id": "wujub", "title": _t("Vücûb, imkân, imtinâ‘", "Necessity, possibility, impossibility", "الوجوب والإمكان والامتناع"),
     "books": "Tehzîb s. 24 · es-Sahâif s. 123–130"},
    {"id": "qidam", "title": _t("Kıdem ve hudûs", "Eternity and origination", "القدم والحدوث"),
     "books": "es-Sahâif s. 108–122"},
    {"id": "wahda", "title": _t("Vahdet ve kesret", "Unity and multiplicity", "الوحدة والكثرة"),
     "books": "Tehzîb s. 30–31 · es-Sahâif s. 108–122"},
    {"id": "illa", "title": _t("İllet ve ma‘lûl", "Cause and effect", "العلة والمعلول"),
     "books": "Tehzîb s. 31–33 · es-Sahâif s. 131–164"},
)

QUESTIONS: tuple[dict[str, Any], ...] = (
    # ------------------------------------------------------------------ wujūd
    {
        "id": "wujud_mushtarak", "chapter": "wujud",
        "title": _t("Varlık bütün mevcûdlarda aynı anlamda mı?", "Does “exists” mean the same of everything?", "هل الوجود مشترك معنوي؟"),
        "positions": [
            {"id": "manawi", "name": _t("Ma‘nevî iştirâk: tek bir varlık anlamı vardır", "One shared meaning"),
             "holders": "Fahreddin er-Râzî (Me‘âlim)", "source": _q("wujud_mushtarak")},
            {"id": "lafzi", "name": _t("Lafzî iştirâk: ortak olan yalnız kelimedir; her şeyin varlığı kendi hakikatidir", "Only the word is shared; each thing's existence is its own reality"),
             "holders": "Seyfüddin el-Âmidî (Ğāyetü'l-merâm)", "source": _q("wujud_lafzi")},
        ],
        "arguments": [
            _hamli("taqsim", "manawi", 1,
                   _t("varlık mefhûmu", "the notion of existence", "مسمى الوجود"),
                   _t("vâcib ve mümkine bölünen şey", "what is divided into necessary and possible", "مورد التقسيم"),
                   _t("iki kısım arasında ortak", "shared by both divisions", "مشترك بين القسمين"),
                   ("A", D), ("A", D), _q("wujud_mushtarak")),
        ],
        "objections": [
            _obj("taqsim", "minor",
                 _t("Bölme lafzın bölünmesi olabilir: “ayn” da göze ve pınara ayrılır, ama ortak bir anlam yoktur.",
                    "The division may be of the word: “bank” divides into river banks and money banks with no shared meaning."),
                 COMMON,
                 _t("Lafız bölünseydi, bir şeyin var olduğunu kesin bilip vâcib mi mümkin mi olduğunda tereddüt edemezdik; oysa ederiz.",
                    "Then we could not be certain that a thing exists while doubting whether it is necessary or possible; yet we can."),
                 COMMON),
        ],
        "modern": {
            "counterpart": _t("Quine: varlık, niceleyicinin (∃) söylediğidir ve tek anlamlıdır. Karşı taraf: Kris McDaniel'in ontolojik çoğulculuğu, varlığın birden çok tarzı olduğunu savunur.",
                              "Quine: to be is what the quantifier ∃ says, in one sense. Against: Kris McDaniel's ontological pluralism, on which there are several ways of being."),
            "breaks": _t("Râzî'de varlık, şeylere yüklenen bir mefhûmdur (birinci derece). Frege ve Quine'da ∃ şeylere değil kavramlara dairdir. “Tek anlamlı” sonucu ortaktır, tek anlamlı olduğu söylenen şey değildir.",
                         "For Rāzī existence is a notion predicated of things (first order). For Frege and Quine ∃ speaks of concepts, not things. They share the verdict “univocal”, but not what is said to be univocal."),
            "works": ["W. V. Quine, “On What There Is” (1948)", "Kris McDaniel, The Fragmentation of Being (2017)"],
        },
        "machine": {"concepts": ["vücud", "iştirak"], "cases": []},
    },
    {
        "id": "wujud_zaid", "chapter": "wujud",
        "title": _t("Varlık mâhiyete zâid mi?", "Is existence something over and above quiddity?", "هل الوجود زائد على الماهية؟"),
        "positions": [
            {"id": "zaid", "name": _t("Zâiddir", "It is additional"), "holders": "Fahreddin er-Râzî (Me‘âlim)", "source": _q("wujud_zaid")},
            {"id": "ayn", "name": _t("Her şeyde mâhiyetin aynıdır", "It is identical with quiddity in everything"),
             "holders": "Seyfüddin el-Âmidî (Ğāyetü'l-merâm)", "source": _q("wujud_nafs")},
            {"id": "wajib_ayn", "name": _t("Mümkinde zâid, Vâcib'de hakikatin kendisidir", "Additional in the possible, identical with reality in the Necessary"),
             "holders": "İbn Sînâ (Râzî'nin nakliyle / as reported by Rāzī)", "source": _q("wujud_wajib_ibnsina")},
        ],
        "arguments": [
            _hamli("tafriqa", "zaid", 2,
                   _t("siyahın varlığı", "the existence of black", "وجود السواد"),
                   _t("siyaha yüklenmesi “siyah siyahtır”dan fazlasını bildiren", "what tells us more of black than “black is black”", "ما يفيد حمله على السواد"),
                   _t("siyahlığın kendisi", "blackness itself", "نفس السوادية"),
                   ("A", D), ("E", D), _q("wujud_zaid"),
                   _t("İki öncül de zarûrî: netîcenin zarûrî mi dâimî mi olacağı, zarûriyye aksindeki ihtilafa bağlıdır.",
                      "Both premises are necessary, so whether the conclusion is necessary or perpetual turns on the disputed conversion rule.")),
            _hamli("taraddud", "zaid", 2,
                   _t("âlemin mâhiyeti", "the quiddity of the world", "ماهية العالم"),
                   _t("hem varlığı hem yokluğu düşünülebilen", "what can be thought both existent and non-existent", "ما يمكن أن يكون موجودا ومعدوما"),
                   _t("mevcûd olmak bakımından mevcûd", "the existent as existent", "الموجود من حيث هو موجود"),
                   ("A", D), ("E", D), _q("wujud_zaid_2")),
            _hamli("wajib_malum", "zaid", 2,
                   _t("Vâcib'in kayıtlı varlığı", "the Necessary's existence, so qualified", "وجود الواجب المقيد"),
                   _t("insanlarca bilinen", "known to creatures", "معلوم للخلق"),
                   _t("Vâcib'in hakikati", "the reality of the Necessary", "حقيقة الواجب"),
                   ("A", P), ("E", P), _q("wujud_wajib_ibnsina"),
                   _t("Râzî'nin İbn Sînâ'ya karşı delili.", "Rāzī's argument against Avicenna.")),
        ],
        "objections": [
            _obj("tafriqa", "form",
                 _t("“Siyah siyahtır” ile “siyah mevcuttur” arasındaki fark, iki ayrı şey olduğunu değil iki ayrı mefhûm olduğunu gösterir. Ziyâdelik zihindedir, hâriçte değildir.",
                    "The difference between the two sentences shows two notions, not two things. The addition is in the mind, not outside it."),
                 COMMON),
            _obj("wajib_malum", "middle",
                 _t("“Bilinen” orta terimi vecihe göre değişir: bir şey bir yönden bilinip başka yönden bilinmeyebilir. Vahdet-i cihet yoksa orta terim tekrar etmez.",
                    "The middle term “known” shifts with the aspect: one thing can be known under one description and unknown under another. Then the middle term does not recur."),
                 _src("derived", "sekiz vahdet şartının uygulanması / applying the eight unities")),
            _obj("wajib_malum", "conclusion",
                 _t("Varlık mâhiyete sıfat olsaydı ona muhtaç ve dolayısıyla mümkin olurdu; mâhiyet de kendi varlığından önce var olurdu (İbn Sînâ'nın hücceti, Râzî'nin nakliyle).",
                    "If existence were an attribute of the quiddity it would need it and so be possible, and the quiddity would exist before its own existence (Avicenna's proof, as Rāzī reports it)."),
                 _src("paraphrase", "Me‘âlim s. 51"),
                 _t("Mâhiyet, kendisi olmak bakımından o varlığı gerektirebilir; nitekim mümkinlerde mâhiyet kendisi olmak bakımından varlığı kabul eder.",
                    "The quiddity, taken just as itself, may require that existence, as in possible things the quiddity just as itself receives it."),
                 _q("lawazim_mahiyya")),
        ],
        "modern": {
            "counterpart": _t("Kant: varlık “gerçek bir yüklem” değildir (KrV A598/B626). Frege: “sabah yıldızı akşam yıldızıdır” bilgi verir, “sabah yıldızı sabah yıldızıdır” vermez; oysa gösterilen aynıdır. Üçüncü delilin yapısı da “maskeli adam” örneğindekidir.",
                              "Kant: being is not a “real predicate” (CPR A598/B626). Frege: “the morning star is the evening star” informs and “the morning star is the morning star” does not, though the reference is one. The third argument has the shape of the masked-man example."),
            "breaks": _t("Kant ile Râzî bir noktada birleşir: ikisi de varlığın mâhiyetin içeriğine girmediğini söyler. Ayrılık, varlığın yine de şeye âit bir sıfat olup olmadığındadır. Frege'nin ayrımı ise ziyâdeliği zihnî sayan sonraki kelâmcılara daha yakındır.",
                         "Kant and Rāzī agree on one point: existence is no part of a quiddity's content. They part on whether it is still an attribute of the thing. Frege's distinction is closer to those later theologians who place the addition in the mind."),
            "works": ["Kant, Kritik der reinen Vernunft, A592–602/B620–630", "Frege, “Über Sinn und Bedeutung” (1892)"],
        },
        "machine": {"concepts": ["mahiyet", "vücud", "ziyade"], "cases": []},
    },
    {
        "id": "madum_shay", "chapter": "wujud",
        "title": _t("Ma‘dûm bir “şey” midir?", "Is the non-existent a “thing”?", "هل المعدوم شيء؟"),
        "positions": [
            {"id": "thabit", "name": _t("Mümkin ma‘dûm sâbittir", "The possible non-existent is established (thābit)"),
             "holders": "Mu‘tezile'nin çoğu (Râzî'nin nakliyle / as reported by Rāzī)", "source": _q("madum_mutazila")},
            {"id": "nafy", "name": _t("Ma‘dûm şey değildir", "The non-existent is no thing"),
             "holders": "Fahreddin er-Râzî (Me‘âlim)", "source": _q("madum_laysa_shay")},
            {"id": "dhihni", "name": _t("Hâriçte yok, zihinde vardır", "Absent outside, present in the mind"),
             "holders": "Teftâzânî (Tehzîb), Âmidî (küllîler hakkında / on universals)", "source": _q("hal_amidi")},
        ],
        "arguments": [
            _hamli("tamayuz", "thabit", 1,
                   _t("ma‘dûm", "the non-existent", "المعدوم"), _t("(bilgide) ayırt edilen", "distinct (in knowledge)", "متميز"),
                   _t("sâbit", "established", "ثابت"), ("A", D), ("A", D), _q("madum_mutazila")),
            _istisnai("taqarrur", "nafy",
                      _t("mâhiyetler varlıksız olarak kendi başına sâbit olsaydı", "if quiddities were established without existence"),
                      _t("varlıktan uzak oldukları hâlde varlıkla nitelenmiş olurlardı", "they would have existence while lacking it"),
                      "deny_consequent",
                      _t("mâhiyetler varlıksız sâbit değildir", "quiddities are not established without existence"), _q("madum_dalil")),
            _hamli("hukm_ijabi", "dhihni", 1,
                   _t("hâriçte yok olan (Ankā)", "what is absent outside (the phoenix)", "المعدوم في الخارج"),
                   _t("hakkında doğru olumlu hüküm verilen", "what a true affirmative judgement is about", "المحكوم عليه بإيجاب صادق"),
                   _t("bir tür varlığı olan", "what has some mode of existence", "ما له نحو وجود"),
                   ("A", A1), ("A", D), _src("catalogue", "Tehzîb s. 19 (Türkçe/İngilizce özet)")),
        ],
        "objections": [
            _obj("tamayuz", "major",
                 _t("Nakz: imkânsızlar, yakut dağ ve cıva deniz de bilgide ayırt edilir; oysa bunların sırf yokluk olduğunda ittifak vardır.",
                    "Counter-example: impossibles, a mountain of ruby and a sea of mercury are also distinct in knowledge, yet all agree that they are nothing."),
                 _q("madum_jawab")),
            _obj("tamayuz", "major",
                 _t("Bilinen olmak şey olmayı gerektirmez: Bâkıllânî ma‘dûmu “bilinen, fakat ne şey ne mevcûd olan” diye anar.",
                    "Being known does not make something a thing: al-Bāqillānī speaks of the non-existent as known, yet neither a thing nor existent."),
                 _q("madum_baqillani")),
            _obj("hukm_ijabi", "major",
                 _t("İlim yalnız bir izâfetse, zihinde ayrı bir varlık gerekmez.", "If knowledge is only a relation, no separate mental existence is required."), COMMON,
                 _t("Sırf yokluğa izâfet kurulamaz; izâfetin iki ucu olmalıdır.", "There is no relation to sheer nothing; a relation needs both its terms."),
                 _src("catalogue", "Tehzîb s. 19")),
        ],
        "modern": {
            "counterpart": _t("Meinong: “altın dağ altındandır” doğruysa, var olmasa da altın dağ bir nesnedir. Russell ve Quine bunu reddeder: cümle, betimleme açıldığında bir nesneye değil bir niceleyiciye dayanır.",
                              "Meinong: if “the golden mountain is golden” is true, the golden mountain is an object although it does not exist. Russell and Quine refuse: once the description is analysed the sentence rests on a quantifier, not an object."),
            "breaks": _t("Mu‘tezile yalnız mümkin ma‘dûma sübût verir, imkânsızı dışarıda bırakır. Meinong yuvarlak kareyi de nesne sayar. Bu yüzden Râzî'nin imkânsızlarla yaptığı nakz Mu‘tezile'yi sıkıştırır, Meinong'u aynı şekilde sıkıştırmaz.",
                         "The Muʿtazila grant thinghood to the possible non-existent only and leave out the impossible. Meinong counts the round square as an object too. So Rāzī's counter-example from impossibles presses the Muʿtazila but not Meinong in the same way."),
            "works": ["Alexius Meinong, “Über Gegenstandstheorie” (1904)", "Bertrand Russell, “On Denoting” (1905)", "Timothy Williamson, Modal Logic as Metaphysics (2013)"],
        },
        "machine": {"concepts": ["ma'dum", "vücud-ı zihni"], "cases": ["tahdhib_wujud_dhihni", "khunaji_madula_vs_saliba"]},
    },
    # ------------------------------------------------------------------ wujūb / imkān
    {
        "id": "mumkin_murajjih", "chapter": "wujub",
        "title": _t("Mümkin müreccihsiz var olabilir mi?", "Can the possible come to be with nothing to tip the balance?", "هل يترجح الممكن بلا مرجح؟"),
        "positions": [
            {"id": "ihtiyac", "name": _t("Olamaz; bir müreccih gerekir", "No; something must tip it"),
             "holders": "Fahreddin er-Râzî (Me‘âlim)", "source": _q("mumkin_murajjih")},
            {"id": "ihtiyar", "name": _t("Muhtâr fâil, iki eşitten birini ayrıca bir sebep olmadan seçebilir", "A free agent may choose between equals without a further reason"),
             "holders": "Teftâzânî (Tehzîb)", "source": _src("catalogue", "Tehzîb s. 24")},
        ],
        "arguments": [
            _hamli("tasawi", "ihtiyac", 2,
                   _t("mümkin", "the possible in itself", "الممكن لذاته"),
                   _t("zâtına göre varlığı ve yokluğu eşit olan", "that for whose essence being and non-being are equal", "ما استوى طرفاه بالنسبة إليه"),
                   _t("varlığı kendi zâtından ağır basan", "that whose essence tips it into being", "ما يترجح وجوده من ذاته"),
                   ("A", D), ("E", D), _q("mumkin_tanaqud")),
        ],
        "objections": [
            _obj("tasawi", "conclusion",
                 _t("Önünde iki eşit yol bulunan kaçak ve iki eşit ekmek bulunan aç, birini seçer.", "The fugitive with two equal roads and the hungry man with two equal loaves do choose one."),
                 _src("catalogue", "Tehzîb s. 24"),
                 _t("Bu tercîhtir (fâilin eşitlerden birini seçmesi), tereccüh değildir (bir tarafın fâilsiz ağır basması). Delilin yasakladığı ikincisidir.",
                    "That is tarjīḥ, an agent preferring one of two equals, not tarajjuḥ, a side prevailing with no agent. The argument forbids the second."),
                 COMMON),
            _obj("tasawi", "conclusion",
                 _t("Gazzâlî: eşit iki hurma karşısındaki kişi, bir şeyi benzerinden ayıran bir sıfatla (irâde) birini alır; ağır basan bir yan aranmaz.",
                    "Al-Ghazālī: before two equal dates a person takes one by an attribute, the will, that singles a thing out from its like; no preponderant side is needed."),
                 _q("tamyiz_mithl"),
                 _t("Felâsifenin itirazı (Gazzâlî'nin nakliyle): benzer olan ayırt edilemez, ayırt edilen de benzer değildir; böyle bir sıfat çelişiktir.",
                    "The philosophers' objection, as al-Ghazālī reports it: what is alike is not distinguished, and what is distinguished is not alike, so such an attribute is contradictory."),
                 _q("tamyiz_mithl_itiraz")),
            _obj("tasawi", "conclusion",
                 _t("Netîce “kendi zâtından ağır basmaz” der. “Öyleyse başkasından ağır basar” için ayrıca “sebepsiz ağır basma yoktur” öncülü gerekir; Râzî bunu bedîhî sayar.",
                    "The conclusion says only “not tipped by itself”. To reach “tipped by another” one needs the further premise that nothing is tipped by nothing; Rāzī takes this as self-evident."),
                 _src("derived", "netîcenin kıyastan okunması / read off the syllogism")),
        ],
        "modern": {
            "counterpart": _t("Yeter sebep ilkesi (Leibniz). Hume, sebepsiz başlangıcın tasavvur edilebildiğini söyleyerek itiraz eder (Treatise 1.3.3). Van Inwagen'e göre ilke tam genelliğiyle alınırsa her doğru zorunlu olur (modal çöküş).",
                              "The principle of sufficient reason (Leibniz). Hume objects that a beginning without a cause is conceivable (Treatise 1.3.3). Van Inwagen argues that the principle in full generality makes every truth necessary (modal collapse)."),
            "breaks": _t("Kelâmdaki ilke mümkinin varlığı hakkındadır, her doğru önerme hakkında değil. Van Inwagen'in delili “bütün mümkin doğruların birleşimi”ni ister; dolayısıyla buraya ancak ek bir öncülle taşınır. Muhtâr fâil cevabı tam da bu çöküşü önlemek içindir.",
                         "The kalām principle is about the existence of the possible, not about every true proposition. Van Inwagen needs the conjunction of all contingent truths, so his argument carries over only with an extra premise. The free-agent reply is aimed at avoiding just that collapse."),
            "works": ["Leibniz, Monadologie §32", "Hume, A Treatise of Human Nature 1.3.3", "Peter van Inwagen, An Essay on Free Will (1983)"],
        },
        "machine": {"concepts": ["imkan", "tercih", "müreccih"], "cases": ["tahdhib_ma_lam_yajib", "frankfurt_alternative_possibilities"]},
    },
    {
        "id": "wajib_dhati_ghayri", "chapter": "wujub",
        "title": _t("Aynı şey hem zâtıyla hem başkasıyla vâcib olabilir mi?", "Can one thing be necessary by itself and by another?", "هل يكون الشيء واجبا لذاته ولغيره معا؟"),
        "positions": [
            {"id": "imtina", "name": _t("Olamaz", "It cannot"), "holders": "Fahreddin er-Râzî (Me‘âlim)", "source": _q("wajib_khassa_1")},
        ],
        "arguments": [
            _hamli("tawaqquf", "imtina", 2,
                   _t("zâtıyla vâcib", "the necessary by itself", "الواجب لذاته"), _t("başkasına bağlı", "dependent on another", "المتوقف على الغير"),
                   _t("başkasıyla vâcib", "the necessary by another", "الواجب لغيره"), ("E", D), ("A", D), _q("wajib_khassa_1")),
        ],
        "objections": [
            _obj("tawaqquf", "major",
                 _t("“Zarûret” burada iki ayrı şeydir: “insan zarûreten hayvandır” (zarûriyye-i mutlaka) zât var oldukça zorunludur; insanın kendisi ise mümkindir. Kaziyyenin zarûreti, mevzûun vâcib olması demek değildir.",
                    "“Necessity” is two things here: “man is necessarily an animal” (ḍarūriyya muṭlaqa) is necessary as long as the essence exists, while man himself is only possible. A necessary proposition does not make its subject necessary."),
                 _src("derived", "zarûriyye-i mutlakanın tarifi / the definition of ḍarūriyya muṭlaqa")),
        ],
        "modern": {
            "counterpart": _t("Kripke, “zayıf zorunluluk” ile güçlü zorunluluğu ayırır: Hesperus = Phosphorus, nesne var olduğu her dünyada doğrudur, ama nesne her dünyada var olmak zorunda değildir.",
                              "Kripke separates weak from strong necessity: Hesperus = Phosphorus holds in every world where the object exists, but the object need not exist in every world."),
            "breaks": _t("Kripke'nin zayıf zorunluluğu zarûriyye-i mutlakaya yakındır. Ancak kelâmdaki “başkasıyla vâcib”, illeti bulunduğu için var olması gereken demektir; dünyalar üzerinden değil, illete bağlılıkla tanımlanır. Tek bir □ bu üçünü ayıramaz.",
                         "Kripke's weak necessity is close to ḍarūriyya muṭlaqa. But “necessary by another” means bound to exist because its cause is there; it is defined by dependence on a cause, not over worlds. A single □ cannot tell the three apart."),
            "works": ["Saul Kripke, “Identity and Necessity” (1971)", "Saul Kripke, Naming and Necessity (1980)"],
        },
        "machine": {"concepts": ["vacib", "zaruriyye"], "cases": ["kripke_water_h2o_necessity", "plantinga_modal_ontological"]},
    },
    # ------------------------------------------------------------------ qidam / ḥudūth
    {
        "id": "huduth_alam", "chapter": "qidam",
        "title": _t("Cisimler hâdis midir?", "Did bodies begin to exist?", "هل الأجسام محدثة؟"),
        "positions": [
            {"id": "hadith", "name": _t("Hâdistir", "They began"), "holders": "Kelâmcılar; er-Râzî (Me‘âlim)", "source": _q("huduth_ajsam")},
            {"id": "qadim", "name": _t("Âlem Allah'tan ayrı düşmez; ezelîdir", "The world never lags behind God; it is eternal"),
             "holders": "Felâsife (Râzî'nin nakliyle / as reported by Rāzī)", "source": _q("qidam_hujja")},
        ],
        "arguments": [
            _hamli("la_yakhlu", "hadith", 1,
                   _t("cisim", "body", "الجسم"), _t("hâdislerden hâlî olmayan", "what is never free of things that begin", "ما لا يخلو عن الحوادث"),
                   _t("hâdis", "originated", "حادث"), ("A", P), ("A", D), _q("hawadith_50")),
            _istisnai("sukun_haraka", "hadith",
                      _t("cisim ezelî olsaydı", "if body were eternal"), _t("ezelde ya hareketli ya sâkin olurdu", "it would be moving or at rest from eternity"),
                      "deny_consequent", _t("cisim ezelî değildir", "body is not eternal"), _q("huduth_ajsam"),
                      _t("İki şık ayrı ayrı çürütülür; hareketinki: “öncesi bulunmak hareketin mâhiyetindendir, ezel ise öncesizliktir.”",
                         "Each horn is refuted separately; for motion: having something before it belongs to its quiddity, and eternity is having nothing before.")),
            _istisnai("tamam_illa", "qadim",
                      _t("Allah'ın îcâdı için gereken her şey ezelde mevcutsa", "if all that God's making requires was there from eternity"),
                      _t("âlem O'ndan geri kalmaz", "the world does not lag behind Him"),
                      "affirm_antecedent", _t("âlem geri kalmaz (kadîmdir)", "the world does not lag (is eternal)"), _q("qidam_hujja")),
        ],
        "objections": [
            _obj("la_yakhlu", "major",
                 _t("Her bir hâdisin başlangıcı olması, dizinin başlangıcı olmasını gerektirmez. “Her hareketten önce bir hareket vardır” ile “hepsinden önce hareketsizlik vardır” farklıdır (∀∃ ile ∃∀).",
                    "That each originated thing has a beginning does not give the series one. “Before each motion there is a motion” differs from “there is something before them all” (∀∃ against ∃∀)."),
                 _src("derived", "niceleyici sırası / quantifier order"),
                 _t("Her birinden önceki yokluğun başlangıcı yoktur; bu yoklukların hepsi ezelde bir aradadır. Onlarla birlikte bir mevcûd bulunsaydı, önce gelen sonra gelenle beraber olurdu.",
                    "The non-existence before each one has no beginning, and all these non-existences are together in eternity. Were any existent there with them, the prior would be simultaneous with the posterior."),
                 _q("adamat")),
            _obj("tamam_illa", "conclusion",
                 _t("Nakz: delil doğru olsaydı bütün mevcûdlar Allah'ın devâmıyla dâim olur, âlemde hiçbir şey değişmezdi.",
                    "Counter-example: if the argument held, everything would last as God lasts, and nothing in the world would change."),
                 _q("qidam_jawab")),
        ],
        "modern": {
            "counterpart": _t("W. L. Craig'in “kelâm kozmolojik delili”: başlayan her şeyin sebebi vardır; evren başlamıştır. Kant'ın birinci antinomisi iki tarafın da delilini kurar.",
                              "W. L. Craig's “kalām cosmological argument”: whatever begins has a cause; the universe began. Kant's first antinomy builds an argument for each side."),
            "breaks": _t("Craig ikinci öncülü kısmen kozmolojiye (büyük patlama) dayandırır; kelâmın delili ise cisim ve arazların mâhiyetine dayanır ve deneysel bir bulguyla ne doğrulanır ne çürütülür. Kant'ta antinomi aklın sınırını gösterir, kelâmcı ise bir tarafın delilini burhân sayar.",
                         "Craig rests the second premise partly on cosmology (the big bang); the kalām proof rests on the nature of bodies and accidents and is neither confirmed nor refuted by an empirical finding. For Kant the antinomy marks a limit of reason; the theologian counts one side as demonstrated."),
            "works": ["William Lane Craig, The Kalām Cosmological Argument (1979)", "Kant, Kritik der reinen Vernunft, A426–433/B454–461"],
        },
        "machine": {"concepts": ["hudus", "kıdem", "âlem"], "cases": ["kalam_qadim_alam_tasalsul", "tahdhib_burhan_tatbiq"]},
    },
    {
        "id": "illat_ihtiyac", "chapter": "qidam",
        "title": _t("Sebebe muhtaçlığın illeti imkân mı, hudûs mu?", "Do things need a cause because they are possible or because they began?", "علة الحاجة: الإمكان أم الحدوث؟"),
        "positions": [
            {"id": "imkan", "name": _t("İmkân", "Possibility"), "holders": "Fahreddin er-Râzî (Me‘âlim); felâsife", "source": _q("ihtiyaj_imkan")},
            {"id": "huduth", "name": _t("Hudûs (veya hudûs ile imkân)", "Origination (alone or with possibility)"), "holders": "Kelâmcıların çoğuna nispet edilir / attributed to most theologians", "source": COMMON},
        ],
        "arguments": [
            _hamli("taakhkhur", "imkan", 2,
                   _t("hudûs", "origination", "الحدوث"), _t("ihtiyaçtan mertebece sonra gelen", "what is posterior in rank to the need", "المتأخر عن الحاجة"),
                   _t("ihtiyacın illeti", "the ground of the need", "علة الحاجة"), ("A", D), ("E", D), _q("ihtiyaj_taakhkhur")),
        ],
        "objections": [
            _obj("taakhkhur", "minor",
                 _t("“Hudûs” ile fiilen olmuş hudûs değil, “olursa öncesinde yokluk bulunacak” olma özelliği kastediliyorsa, bu özellik varlıktan sonra gelmez.",
                    "If “origination” means not the event but the property of being such as to be preceded by non-existence, that property is not posterior to existence."),
                 COMMON),
        ],
        "modern": {
            "counterpart": _t("Koruma tartışması: var olan bir şeyin var kalmak için de sebebe ihtiyacı var mı? Kvanvig ve McCann ilâhî korumayı savunur; “varoluşsal eylemsizlik” görüşü, şeylerin kendiliğinden var kaldığını söyler.",
                              "The debate on conservation: does a thing need a cause to go on existing as well? Kvanvig and McCann defend divine conservation; the “existential inertia” view says things persist by themselves."),
            "breaks": _t("İllet imkânsa ihtiyaç bekāda da sürer, çünkü imkân mâhiyetin ayrılmaz lâzımıdır; hudûssa var olduktan sonra ihtiyaç sorusu açık kalır. Modern tartışma ise çoğunlukla fizikteki eylemsizlik benzetmesinden yürür ve imkânın mâhiyetin lâzımı olduğunu varsaymaz.",
                         "If the ground is possibility, the need lasts through persistence, since possibility never leaves the quiddity; if it is origination, the question reopens once the thing exists. The modern debate mostly runs on the analogy with inertia in physics and does not assume that possibility is inseparable from quiddity."),
            "works": ["J. Kvanvig & H. McCann, “Divine Conservation and the Persistence of the World” (1988)"],
        },
        "machine": {"concepts": ["imkan", "hudus", "illet"], "cases": []},
    },
    # ------------------------------------------------------------------ waḥda / kathra
    {
        "id": "wajib_basit", "chapter": "wahda",
        "title": _t("Vâcib mürekkeb olabilir mi?", "Can the Necessary be composite?", "هل يكون الواجب مركبا؟"),
        "positions": [
            {"id": "basit", "name": _t("Olamaz; basittir", "No; it is simple"), "holders": "Fahreddin er-Râzî (Me‘âlim)", "source": _q("wajib_la_murakkab")},
        ],
        "arguments": [
            _hamli("iftiqar", "basit", 1,
                   _t("mürekkeb", "the composite", "المركب"), _t("başkasına (cüz'üne) muhtaç", "in need of another (its part)", "المفتقر إلى غيره"),
                   _t("zâtıyla vâcib", "necessary by itself", "الواجب لذاته"), ("A", D), ("E", D), _q("wajib_la_murakkab")),
        ],
        "objections": [
            _obj("iftiqar", "middle",
                 _t("“Muhtaç” iki anlama gelebilir: varlığını bir fâilden almak veya parçası olmadan bütün olmamak. Suğrâda ikincisi, kübrâda birincisi kastediliyorsa orta terim tekrar etmez.",
                    "“In need” can mean receiving existence from an agent, or not being the whole without the part. If the minor uses the second and the major the first, the middle term does not recur."),
                 _src("derived", "orta terimin birliği / unity of the middle term"),
                 _t("Cüz, bütünden mertebece önce ve ondan başkadır; zâtıyla vâcib ise hiçbir başkasına, hangi tarzda olursa olsun bağlı değildir.",
                    "The part is prior to the whole in rank and other than it; the necessary by itself depends on no other in any way at all."),
                 COMMON),
            _obj("iftiqar", "major",
                 _t("“Zâtıyla vâcib” sözü yalnız dışarıdan bir illeti ve zâtından başkasına muhtaçlığı nefyeder. Âmidî bunu zâtî sıfatlar hakkında söyler; cüzlere taşımak ayrıca delil ister.",
                    "“Necessary by itself” denies only an outside cause and need of anything other than its essence. Al-Āmidī says this of essential attributes; carrying it over to parts needs an argument of its own."),
                 _q("wajib_bi_dhatihi")),
        ],
        "modern": {
            "counterpart": _t("Alvin Plantinga ilâhî basitlik öğretisini eleştirir: Tanrı sıfatlarıyla özdeşse bir sıfat olur. Schaffer ise bütünün parçalarından önce geldiğini savunan bir bircilik önerir.",
                              "Alvin Plantinga criticises divine simplicity: if God is identical with a property, He is a property. Schaffer defends a monism on which the whole is prior to its parts."),
            "breaks": _t("Râzî'nin delili parça–bütün hakkındadır; Plantinga'nın hedefi zât–sıfat özdeşliğidir. Eş‘arîler terkibi reddeder ama sıfatları zâtın aynı saymaz, dolayısıyla Plantinga'nın itirazı doğrudan onlara yönelmez. Schaffer'in önceliği ise delilin suğrâsını (bütün parçaya muhtaçtır) reddeder.",
                         "Rāzī argues about part and whole; Plantinga's target is the identity of essence and attribute. The Ashʿarīs reject composition but do not identify the attributes with the essence, so his objection does not hit them directly. Schaffer's priority of the whole denies this argument's minor premise."),
            "works": ["Alvin Plantinga, Does God Have a Nature? (1980)", "Jonathan Schaffer, “Monism: The Priority of the Whole” (2010)"],
        },
        "machine": {"concepts": ["terkib", "vahdet"], "cases": ["kalam_sifat_qadim"]},
    },
    {
        "id": "ittihad", "chapter": "wahda",
        "title": _t("İki şey bir olabilir mi?", "Can two things become one?", "هل يتحد الاثنان؟"),
        "positions": [
            {"id": "muhal", "name": _t("Gerçek ittihâd muhâldir", "Real union is impossible"), "holders": "Fahreddin er-Râzî (Me‘âlim)", "source": _q("ittihad")},
        ],
        "arguments": [
            _istisnai("taqsim_ittihad", "muhal",
                      _t("iki şey gerçekten bir olsaydı", "if two things really became one"),
                      _t("ya ikisi de kalır, ya ikisi de yok olur, ya biri yok olurdu; ve sonuç yine bir şey olurdu", "both would remain, or both perish, or one perish, and still be one thing"),
                      "deny_consequent", _t("iki şey gerçekten bir olmaz", "two things never really become one"), _q("ittihad"),
                      _t("Üç şıkkın her biri ayrı ayrı “bir oldular” iddiasını bozar.", "Each of the three cases undoes the claim that they became one.")),
        ],
        "objections": [
            _obj("taqsim_ittihad", "consequent",
                 _t("Su ile şarabın karışması gibi hallerde parçalar kalır ama yeni bir bütün oluşur.", "When water and wine mix, the parts remain and yet a new whole arises."),
                 _src("derived"),
                 _t("Bu terkîbdir, ittihâd değildir: birinin diğeri olması söz konusu değildir.", "That is composition, not union: neither has become the other."),
                 _src("derived")),
        ],
        "modern": {
            "counterpart": _t("Özdeşliğin zorunluluğu (Barcan Marcus, Kripke): a = b ise zorunlu olarak a = b; dolayısıyla iki olan sonradan bir olamaz. Parfit'in birleşme örnekleri, kişilerde “hayatta kalma”nın özdeşlik olmadan da mümkün olduğunu ileri sürer.",
                              "The necessity of identity (Barcan Marcus, Kripke): if a = b then necessarily a = b, so what are two cannot later be one. Parfit's fusion cases suggest that persons may survive without identity."),
            "breaks": _t("Sonuç aynı, dayanak farklıdır: Kripke Leibniz yasasından ve her şeyin kendisiyle zorunlu özdeşliğinden, Râzî varlık–yokluk taksîminden çıkarır. Parfit'in “hayatta kalma”sı ise ittihâd iddiası değildir.",
                         "The result is the same but the ground differs: Kripke argues from Leibniz's law and each thing's necessary self-identity, Rāzī from an exhaustive division into remaining and perishing. Parfit's “survival” makes no claim of union."),
            "works": ["Ruth Barcan Marcus, “The Identity of Individuals in a Strict Functional Calculus of Second Order” (1947)", "Derek Parfit, Reasons and Persons (1984)"],
        },
        "machine": {"concepts": ["ittihad", "vahdet"], "cases": []},
    },
    {
        "id": "wahid_sudur", "chapter": "wahda",
        "title": _t("Birden yalnız bir mi çıkar?", "Does only one come from the one?", "هل لا يصدر عن الواحد إلا الواحد؟"),
        "positions": [
            {"id": "sudur", "name": _t("Birden ancak bir çıkar", "Only one comes from the one"), "holders": "Felâsife (Âmidî'nin nakliyle) / the philosophers (as reported by al-Āmidī)", "source": _q("sudur_naql")},
            {"id": "kathra", "name": _t("Birden çok eser çıkabilir", "Many effects can come from the one"), "holders": "Teftâzânî (Tehzîb)", "source": _src("catalogue", "Tehzîb s. 31")},
        ],
        "arguments": [
            _istisnai("masdariyya", "sudur",
                      _t("basit birden iki eser çıksaydı", "if two effects came from the simple one"),
                      _t("“buna kaynak olma” ile “ona kaynak olma” onda iki ayrı şey olur ve mürekkeb olurdu", "being the source of this and of that would be two things in it, and it would be composite"),
                      "deny_consequent", _t("basit birden iki eser çıkmaz", "two effects do not come from the simple one"), COMMON),
        ],
        "objections": [
            _obj("masdariyya", "consequent",
                 _t("Kaynak olma, aklın kurduğu bir izâfettir (i‘tibârî). İzâfetlerin çokluğu zâtta terkîbi gerektirmez.",
                    "Being a source is a relation the mind considers (iʿtibārī). Many relations do not make the essence composite."),
                 _src("catalogue", "Tehzîb s. 31")),
            _obj("masdariyya", "conclusion",
                 _t("Nakz: kâide doğru olsaydı, birden çıkan da bir olduğu için ondan da yalnız bir çıkardı ve âlemde hiçbir çokluk bulunmazdı.",
                    "Counter-example: if the rule held, what comes from the one is itself one, so only one would come from it too, and there would be no plurality in the world."),
                 _q("sudur_naqd")),
        ],
        "modern": {
            "counterpart": _t("Geach'in “Cambridge değişimi”: bir şey hakkında yeni bir yüklem doğru olur, ama kendisinde hiçbir şey değişmez. Dışsal nitelikler, taşıyıcıda iç çokluk gerektirmez.",
                              "Geach's “Cambridge change”: a new predicate becomes true of a thing while nothing in it changes. Extrinsic properties need no inner multiplicity in their bearer."),
            "breaks": _t("Geach'in ayrımı i‘tibârî–hakîkî ayrımıyla aynı işi görür. Ancak felâsife için sudûr, bilgi veya komşuluk gibi dışsal bir bağ değil, eserin illetin zâtından zorunlu çıkışıdır; bu yüzden “yalnız dışsaldır” cevabı onların öncülünü reddeder, çelişkisini göstermez.",
                         "Geach's distinction does the work of iʿtibārī against real. But for the philosophers emanation is no outward tie like being known or being next to; it is the effect's necessary issue from the cause's essence. So the reply “merely extrinsic” denies their premise rather than showing it inconsistent."),
            "works": ["Peter Geach, God and the Soul (1969)"],
        },
        "machine": {"concepts": ["sudur", "vahid", "kesret"], "cases": ["tahdhib_alwahid_la_yasdur"]},
    },
    # ------------------------------------------------------------------ ʿilla / maʿlūl
    {
        "id": "dawr", "chapter": "illa",
        "title": _t("İki şey birbirinin illeti olabilir mi? (Devir)", "Can two things cause each other? (The circle)", "الدور"),
        "positions": [
            {"id": "batil", "name": _t("Olamaz; devir bâtıldır", "No; the circle is absurd"), "holders": "Fahreddin er-Râzî (Me‘âlim)", "source": _q("dawr")},
        ],
        "arguments": [
            _hamli("iftiqar_nafs", "batil", 1,
                   _t("devrin tarafı", "a party to the circle", "طرف الدور"), _t("kendisine muhtaç olana muhtaç", "in need of what needs it", "المفتقر إلى ما يفتقر إليه"),
                   _t("kendisine muhtaç", "in need of itself", "المفتقر إلى نفسه"), ("A", D), ("A", D), _q("dawr"),
                   _t("Kübrâ, muhtaçlığın geçişli olduğunu varsayar. Ardından “hiçbir şey kendisine muhtaç değildir” ile hulf tamamlanır.",
                      "The major assumes that need is transitive. “Nothing needs itself” then completes the reductio.")),
        ],
        "objections": [
            _obj("iftiqar_nafs", "major",
                 _t("Babalık ve oğulluk birbirini gerektirir ve bunda çelişki yoktur.", "Fatherhood and sonship require each other with no contradiction."),
                 COMMON,
                 _t("Bu beraberlik devridir (devr-i ma‘î): ikisi birlikte bulunur, biri ötekinden önce değildir. Bâtıl olan, önceliğin döndüğü devirdir (devr-i tekaddümî).",
                    "That is the circle of togetherness (dawr maʿī): both are given at once and neither is prior. The absurd one is the circle of priority (dawr taqaddumī)."),
                 COMMON),
        ],
        "modern": {
            "counterpart": _t("Temellendirme (grounding) kuramı bağıntıyı düzensiz, bakışımsız ve geçişli sayar; Kit Fine bunun yerleşik biçimini verir. Ricki Bliss, döngünün her durumda kusurlu olduğunun gösterilmediğini savunur.",
                              "Theories of grounding take the relation to be irreflexive, asymmetric and transitive; Kit Fine gives the standard form. Ricki Bliss argues that circles have not been shown to be vicious in every case."),
            "breaks": _t("Delil, tam olarak iki özelliğe dayanır: geçişlilik ve kendine muhtaç olmama. Modern itirazlar bunlardan birini bırakır. Kelâmdaki ma‘î–tekaddümî ayrımı, bu itirazların konu edindiği örneklerin bir kısmını zaten dışarıda bırakır.",
                         "The argument rests on exactly two properties: transitivity, and nothing needing itself. Modern objections drop one of them. The kalām distinction between the two circles already sets aside some of the cases those objections appeal to."),
            "works": ["Kit Fine, “Guide to Ground” (2012)", "Ricki Bliss, “Viciousness and Circles of Ground” (2014)"],
        },
        "machine": {"concepts": ["devir", "illet"], "cases": ["tahdhib_wujub_nazar"]},
    },
    {
        "id": "tasalsul", "chapter": "illa",
        "title": _t("İlletler sonsuza gidebilir mi? (Teselsül)", "Can causes go back without end? (The regress)", "التسلسل"),
        "positions": [
            {"id": "batil", "name": _t("Gidemez; hâriçte bir Vâcib'de son bulur", "No; they end in a Necessary outside the series"),
             "holders": "er-Râzî (Me‘âlim), el-Âmidî (Ğāyetü'l-merâm)", "source": _q("tasalsul")},
        ],
        "arguments": [
            _hamli("majmu", "batil", 1,
                   _t("mümkinlerin toplamı", "the whole of the possibles", "مجموع الممكنات"), _t("mümkin olana muhtaç", "in need of what is possible", "المفتقر إلى الممكن"),
                   _t("mümkin (müessire muhtaç)", "possible (in need of a cause)", "ممكن"), ("A", D), ("A", D), _q("tasalsul")),
            _hamli("kharij", "batil", 2,
                   _t("bütün mümkinlerin dışındaki müessir", "the cause outside all possibles", "الخارج عن كل الممكنات"),
                   _t("mümkinlerin toplamına dâhil", "included in the whole of the possibles", "داخل في المجموع"),
                   _t("mümkin", "possible", "الممكن"), ("E", D), ("A", D), _q("tasalsul_kharij")),
        ],
        "objections": [
            _obj("majmu", "minor",
                 _t("Toplam, birimlerinden ayrı bir mevcûd değildir. Her birimin illeti gösterilince açıklanacak bir şey kalmaz.",
                    "The whole is no existent besides its units. Once each unit has its cause, nothing is left to explain."),
                 _q("majmu_ghazali"),
                 _t("Toplama bakmak birimlere bakmaktan başkadır; toplamın hakikati, birimlerinden her birinin hakikati değildir.",
                    "Looking at the whole is not looking at the units; the reality of the whole is not the reality of each of its units."),
                 _q("jumla_amidi")),
            _obj("majmu", "conclusion",
                 _t("Toplamın illeti, kendi birimlerinden biri olabilir.", "The cause of the whole may be one of its own units."),
                 _src("paraphrase", "Me‘âlim s. 44"),
                 _t("Olamaz: toplamı var eden, her birimi var eder; o hâlde o birim kendisinin de illeti olurdu.",
                    "It cannot: what causes the whole causes each unit, so that unit would be its own cause."),
                 _q("juz_muaththir")),
        ],
        "modern": {
            "counterpart": _t("Hume (Dialogues IX) ve Paul Edwards: parçaların her birini açıklamak bütünü açıklamaktır. William Rowe karşı çıkar: neden boş olmayıp da bu dizinin var olduğu ayrı bir sorudur. Burhân-ı tatbîke karşı ise Cantor ve Dedekind: sonsuz bir küme kendi öz alt kümesiyle birebir eşlenebilir.",
                              "Hume (Dialogues IX) and Paul Edwards: to explain each part is to explain the whole. William Rowe answers that why there is this series rather than none is a further question. Against the proof from matching (taṭbīq), Cantor and Dedekind: an infinite set can be matched one to one with a proper part of itself."),
            "breaks": _t("Âmidî'nin “toplam başka, birimler başka” cevabı Rowe'unkine yakındır; fakat Âmidî bunu toplamın mümkin olduğu öncülüyle kurar, Rowe yeter sebep ilkesinin genelliğiyle. Kümeler kuramı sonsuz kümenin çelişkisiz olduğunu gösterir; hâriçte sıralı ve birlikte var olan sonsuz bir illetler dizisinin mümkün olduğunu göstermez. Tatbîk delilinin iddiası ikincisi hakkındadır.",
                         "Āmidī's reply that the whole is one thing and the units another is close to Rowe's; but he builds it on the premise that the whole is possible, Rowe on the generality of sufficient reason. Set theory shows that an infinite set is free of contradiction; it does not show that an ordered infinity of causes can exist together outside the mind, which is what the matching proof denies."),
            "works": ["Hume, Dialogues Concerning Natural Religion, IX", "Paul Edwards, “The Cosmological Argument” (1959)", "William Rowe, The Cosmological Argument (1975)"],
        },
        "machine": {"concepts": ["teselsül", "illet", "burhan-ı tatbik"], "cases": ["tahdhib_burhan_tatbiq", "kalam_qadim_alam_tasalsul"]},
    },
)

# Turkish and English renderings of the quotations. They are this program's, not a published translation's.
QUOTE_TRANSLATIONS: dict[str, dict[str, str]] = {
    "wujud_lafzi": {"tr": "Vücûd ve zât isminin birçok mâhiyete verilmesi ancak lafızda ortaklık yoluyladır, başka türlü değil.",
        "en": "The words “existence” and “essence” are applied to the many quiddities only by sharing in the word, not otherwise."},
    "wujud_nafs": {"tr": "Vücûdun mevcûdun kendisi olduğu yolundaki aslımıza binâen.",
        "en": "On our principle that existence is the existent itself."},
    "wajib_bi_dhatihi": {"tr": "“Zâtıyla vâcib” ile, zâtının dışında illeti olmayan ve zâtından başkasına muhtaç olmayan kastediliyorsa —bu bir sıfat olsun olmasın— doğru olan budur.",
        "en": "If by “necessary by itself” is meant what has no cause outside its essence and no need of anything other than its essence, whether that be an attribute or not, that is correct."},
    "sudur_naql": {"tr": "…ve birden ancak bir çıktığı (iddianız).",
        "en": "…and (your claim) that from the one only one comes."},
    "sudur_naqd": {"tr": "Bir olması, ondan çıkanın bir olmasını gerektirseydi, ma‘lûlünden çıkanın da —o da bir olduğu için— bir olması gerekirdi.",
        "en": "If its being one entailed the unity of what comes from it, then what comes from its effect would also have to be one, since that is one."},
    "tamyiz_mithl": {"tr": "Bir şeyi benzerinden ayırmak şânından olan bir sıfatla, ikisinden birini mutlaka alır.",
        "en": "He will certainly take one of them, by an attribute whose nature is to single a thing out from its like."},
    "tamyiz_mithl_itiraz": {"tr": "Şânı bir şeyi benzerinden ayırmak olan bir sıfat isbât etmek akla sığmaz, hattâ çelişiktir.",
        "en": "To posit an attribute whose nature is to distinguish a thing from its like is unintelligible, indeed contradictory."},
    "majmu_ghazali": {"tr": "Aynı şekilde her biri için “illeti vardır” denir, toplam için “illeti vardır” denmez.",
        "en": "Likewise it is said of each that it has a cause, and it is not said that the whole has a cause."},
    "juz_muaththir": {"tr": "Çünkü toplamda müessir olan, o toplamın her bir ferdinde müessirdir. Toplamda müessir olanı ferdlerinden biri kılarsak o fert kendi kendisinde müessir olur; bu ise muhâldir.",
        "en": "For what produces the whole produces each of its units. If we made one of its units the producer of the whole, that unit would produce itself, which is impossible."},
    "madum_baqillani": {"tr": "Çünkü ma‘dûm bilinir, fakat ne şeydir ne mevcûddur.",
        "en": "For the non-existent is known, yet it is neither a thing nor existent."},
    "wujud_mushtarak": _t("Varlığın adlandırdığı anlam bütün mevcûdlar arasında ortaktır; çünkü mevcûdu vâcib ve mümkine ayırırız, taksîmin konusu ise iki kısım arasında ortaktır.", "What “existence” names is shared by all existents, for we divide the existent into necessary and possible, and what is divided is common to both divisions."),
    "wujud_zaid": _t("Varlık mâhiyetlere zâiddir; çünkü “siyah siyahtır” ile “siyah mevcuttur” sözlerimiz arasındaki farkı kavrarız. Mevcûd olmasından anlaşılan, siyah olmasına zâid olmasaydı bu fark kalmazdı.", "Existence is additional to quiddities, for we grasp the difference between “black is black” and “black exists”. Were what is understood by its existing not additional to its being black, this difference would not remain."),
    "wujud_zaid_2": _t("Akıl “âlem mevcûd da ma‘dûm da olabilir” diyebilir; ama “mevcûd ya mevcuttur ya ma‘dûm” diyemez. Varlık mâhiyetten başka olmasaydı bu fark doğru olmazdı.", "The intellect can say that the world may be existent or non-existent, but not that the existent is either existent or non-existent. Were existence not other than quiddity, this difference would not hold."),
    "wujud_wajib_ibnsina": _t("İbn Sînâ, Allah'ın hakikatinin, mâhiyete ârız olmama kaydıyla kayıtlı varlıktan ibaret olduğu görüşündedir. Bu iki yönden bâtıldır. Birincisi: O'nun hakikatinin insanlarca bilinmediğini ve selbî kayıtla kayıtlı varlığının bilindiğini kabul eder; bilinen ise bilinmeyenden başkadır.", "Avicenna held that God has no reality but existence qualified as not befalling a quiddity. This is false on two counts. First, he agrees that His reality is unknown to creatures and that His existence, so negatively qualified, is known; and the known is other than the unknown."),
    "lawazim_mahiyya": _t("Mâhiyetin, kendisi olmak bakımından o varlığı gerektirmesi niçin câiz olmasın? Nitekim mümkinlerde mâhiyet, kendisi olmak bakımından varlığı kabul eder.", "Why should the quiddity, as it is in itself, not require that existence, just as in possible things the quiddity, as it is in itself, receives existence?"),
    "madum_laysa_shay": _t("Ma‘dûm şey değildir; bununla kastedilen, mâhiyetlerin varlık sıfatından ayrı olarak sâbit olamayacağıdır.", "The non-existent is not a thing; by this is meant that quiddities cannot be established apart from the attribute of existence."),
    "madum_dalil": _t("Mâhiyetler kendi başlarına sâbit olsaydı, zihin dışında sâbit olmakta ortak, özelliklerinde farklı olurlardı… Varlığın anlamı da bundan ibarettir. Öyleyse varlıktan uzakken varlıkla nitelenmiş olmaları gerekirdi; bu ise muhâldir.", "Were quiddities established in themselves, they would share in being established outside the mind and differ in what is proper to each… and existence means nothing but that. So while devoid of existence they would be characterised by existence, which is absurd."),
    "madum_mutazila": _t("Şöyle delil getirdiler: ma‘dûm ayırt edilir; ayırt edilen her şey sâbittir; öyleyse ma‘dûm sâbittir.", "They argued: the non-existent is distinct; everything distinct is established; so the non-existent is established."),
    "madum_jawab": _t("Söylediğiniz, imkânsızların ve yakut dağ, cıva deniz gibi mürekkeblerin tasavvuruyla nakzedilir… Bunlar bilgide ayrıdır, oysa ittifakla sırf yokluktur.", "What you say is refuted by our conceiving impossibles, and composites such as a mountain of ruby and a sea of mercury… These are distinct in knowledge, although by agreement they are sheer negation."),
    "hal_amidi": _t("“Ne mevcuttur ne ma‘dûmdur” denmemeli; “zihinlerde mevcut, hâriçte ma‘dûmdur” denmelidir.", "One should not say that it is neither existent nor non-existent, but that it is existent in minds and non-existent among concrete things."),
    "mumkin_murajjih": _t("Eşit olan mümkinin bir tarafı, müreccih olmadan ötekine ağır basmaz; bunun bilgisi akıl sahiplerinin fıtratında yerleşiktir.", "Neither side of the evenly possible outweighs the other without something to tip it; knowledge of this is fixed in the nature of rational beings."),
    "mumkin_tanaqud": _t("İki taraf ona nispetle eşit olunca, ona nispetle ağır basmanın bulunmaması gerekir; yoksa çelişki doğar.", "Since both sides are equal in relation to it, there can be no preponderance in relation to it; otherwise there is a contradiction."),
    "wajib_khassa_1": _t("Zâtıyla vâcib, başkasına bağlı olmayandır; başkasıyla vâcib, başkasına bağlı olandır. Hem zâtıyla hem başkasıyla vâcib olması iki çelişiğin birleşmesini gerektirir.", "The necessary by itself does not depend on another; the necessary by another does. Being both at once would join two contradictories."),
    "wajib_la_murakkab": _t("Zâtıyla vâcib mürekkeb olmaz; çünkü her mürekkeb cüz'üne muhtaçtır, cüz'ü de ondan başkadır. Öyleyse her mürekkeb başkasına muhtaçtır; başkasına muhtaç olan zâtıyla vâcib olmaz.", "The necessary by itself is not composite, for every composite needs its part, and its part is other than it. So every composite needs another, and what needs another is not necessary by itself."),
    "ihtiyaj_imkan": _t("Mümkinin müessire muhtaç olması imkânından dolayıdır, hudûsundan dolayı değil.", "The possible needs a cause because of its possibility, not because of its origination."),
    "ihtiyaj_taakhkhur": _t("Hudûs bu ihtiyacın illeti, illetinin cüz'ü veya şartı olsaydı, bir şeyin kendisinden mertebelerce sonra gelmesi gerekirdi; bu muhâldir.", "Were origination the ground of that need, or part of the ground, or its condition, a thing would come several ranks after itself, which is absurd."),
    "huduth_ajsam": _t("Cisim ezelî olsaydı ezelde ya sâkin ya hareketli olurdu; iki kısım da bâtıldır.", "Were body eternal, it would in eternity be either at rest or in motion; and both are false."),
    "hawadith_50": _t("Hâdisleri kabul eden her şey hâdislerden hâlî olmaz; hâdislerden hâlî olmayan her şey de hâdistir.", "Whatever receives originated things is never free of them, and whatever is never free of originated things is itself originated."),
    "adamat": _t("Bu yoklukların hepsi ezelde bir aradadır.", "All those non-existences are together in eternity."),
    "qidam_hujja": _t("Allah'ın âlemi var etmesi için gereken her şey ezelde mevcuttu; böyle olunca âlemin O'ndan geri kalmaması gerekir.", "All that is required for His bringing the world into existence was present in eternity; and when this is so, the world cannot lag behind God."),
    "qidam_jawab": _t("Söylediğiniz doğru olsaydı bütün mevcûdların Bârî'nin devâmıyla dâim olması ve âlemde değişen hiçbir şeyin meydana gelmemesi gerekirdi.", "Were what you say correct, all existents would last as the Creator lasts, and nothing changing would occur in the world."),
    "ittihad": _t("İki şeyden biri ötekiyle bir olunca: ikisi de kalırsa ikidirler, bir değil; ikisi de yok olursa mevcûd olan başkasıdır; biri yok olursa ittihâd imkânsızdır, çünkü ma‘dûm mevcûdun aynı olmaz.", "When one of two things unites with the other: if both remain they are two, not one; if both perish, what exists is something else; if one perishes, union is impossible, for the non-existent is not identical with the existent."),
    "dawr": _t("O müessir, kendisinin eseri olan şeyse, her birinin ötekine, dolayısıyla kendisine muhtaç olması gerekir; bu muhâldir.", "If that cause is the very thing that was its effect, each needs the other and so needs itself, which is absurd."),
    "tasalsul": _t("Sonsuza giden teselsül bâtıldır; çünkü o toplam, birimlerinin her birine muhtaçtır, her biri de mümkindir. Mümkine muhtaç olan, mümkin olmaya daha lâyıktır. Öyleyse o toplam mümkindir ve bir müessiri vardır.", "An endless regress is false, for that whole needs each of its units, and each is possible; what needs the possible is all the more possible. So that whole is possible and has a cause."),
    "tasalsul_kharij": _t("Bütün mümkinlerin dışında olan mümkin olmaz, vâcib olur.", "What is outside all possibles is not possible but necessary."),
    "jumla_amidi": _t("Toplama bakmak birimlere bakmaktan başkadır; çünkü toplamın hakikati, birimlerinden her birinin hakikatinden başkadır.", "To consider the whole is not to consider the units, for the reality of the whole is not the reality of each of its units."),
}

STATUS_NOTE = _t(
    "Arapça alıntılar Şâmile'nin sayfa numaralı metninden harekesiz alınmıştır; tercümeler bu programa âittir. Öncüllere verilen cihetler metinlerde yazmaz, programın sûretlendirmesidir.",
    "The Arabic quotations are taken from Shamela's page-numbered text without vowel signs; the translations are this program's. The modalities given to the premises are not stated in the texts; they are this program's formalisation.",
)


@lru_cache(maxsize=1)
def quotes() -> dict[str, dict[str, Any]]:
    raw = json.loads(DEFAULT_QUOTES_PATH.read_text(encoding="utf-8"))
    return {k: {**v, **{lang: QUOTE_TRANSLATIONS[k][lang] for lang in ("tr", "en")}}
            for k, v in raw.items() if k in QUOTE_TRANSLATIONS}


def _with_source(src: dict[str, str] | None) -> dict[str, Any] | None:
    if src is None:
        return None
    return {**src, "label": SOURCE_STATUS[src["status"]], "quote": quotes()[src["quote"]] if src["quote"] else None}


def _istisnai_valid(step: str) -> bool:
    """Truth-table check of the four steps from "if A then C"."""
    premise, conclusion = {
        "affirm_antecedent": (lambda a, c: a, lambda a, c: c),
        "deny_consequent": (lambda a, c: not c, lambda a, c: not a),
        "affirm_consequent": (lambda a, c: c, lambda a, c: a),
        "deny_antecedent": (lambda a, c: not a, lambda a, c: not c),
    }[step]
    rows = [(a, c) for a in (True, False) for c in (True, False) if (not a or c) and premise(a, c)]
    return all(conclusion(a, c) for a, c in rows)


def evaluate_argument(arg: dict[str, Any], school: str = "shamsiyya_gelenbevi") -> dict[str, Any]:
    """Run one argument through the engine and the independent checker."""
    if arg["kind"] == "istisnai":
        ok = _istisnai_valid(arg["step"])
        return {"productive": ok, "verdict": "agree" if ok else "refuted", "conclusion": arg["conclusion"],
                "conclusion_form": None, "conclusion_modality": None}
    fig = Figure(arg["figure"])
    slots = {1: (("S", "M"), ("M", "P")), 2: (("S", "M"), ("P", "M")), 3: (("M", "S"), ("M", "P")), 4: (("M", "S"), ("P", "M"))}[fig.value]
    minor = Proposition.make(*slots[0], Form(arg["minor_form"]), arg["minor_modality"])
    major = Proposition.make(*slots[1], Form(arg["major_form"]), arg["major_modality"])
    res = QiyasEngine(school=school).evaluate(Syllogism(fig, minor, major))
    second = check_mood(school, fig.value, arg["minor_form"], arg["minor_modality"], arg["major_form"], arg["major_modality"])
    c = res.conclusion if res.is_productive else None
    return {"productive": res.is_productive, "verdict": second["verdict"], "conclusion": None,
            "conclusion_form": c.form.value if c else None, "conclusion_modality": c.modality.id if c else None}


def weaken_premises(arg: dict[str, Any], school: str = "shamsiyya_gelenbevi") -> list[dict[str, Any]]:
    """What survives when an opponent grants a premise only in a weaker mode?"""
    out = []
    for slot in ("minor", "major"):
        for modality in (D, P, "mashruta_amma", "urfiyya_amma", A1, "mumkina_amma"):
            r = evaluate_argument({**arg, f"{slot}_modality": modality}, school)
            out.append({"premise": slot, "modality": modality, "original": modality == arg[f"{slot}_modality"],
                        "conclusion_form": r["conclusion_form"], "conclusion_modality": r["conclusion_modality"],
                        "verdict": r["verdict"]})
    return out


def sentence(form: str, subject: str, predicate: str, modality: str | None, lang: str = "tr") -> str:
    """A readable sentence. The modality is named, not worked into the grammar."""
    pattern = {
        "tr": {"A": "“{s}” olan her şey “{p}” olandır.", "E": "“{s}” olan hiçbir şey “{p}” olan değildir.",
               "I": "“{s}” olan bazı şeyler “{p}” olandır.", "O": "“{s}” olan bazı şeyler “{p}” olan değildir."},
        "en": {"A": "Everything that is “{s}” is “{p}”.", "E": "Nothing that is “{s}” is “{p}”.",
               "I": "Something that is “{s}” is “{p}”.", "O": "Something that is “{s}” is not “{p}”."},
    }["tr" if lang == "tr" else "en"][form]
    out = pattern.format(s=subject, p=predicate)
    if modality:
        label = get_modality(modality).label
        out += f" ({label.tr if lang == 'tr' else label.en})"
    return out


def _conditional_sentences(arg: dict[str, Any], lang: str) -> dict[str, str]:
    """The conditional premise, what is then granted or denied, and the conclusion."""
    second = {
        "affirm_antecedent": {"tr": "Mukaddem doğrudur.", "en": "But the antecedent is true."},
        "deny_consequent": {"tr": "Tâlî bâtıldır.", "en": "But the consequent is false."},
        "affirm_consequent": {"tr": "Tâlî doğrudur.", "en": "But the consequent is true."},
        "deny_antecedent": {"tr": "Mukaddem bâtıldır.", "en": "But the antecedent is false."},
    }[arg["step"]][lang]

    def capital(text: str) -> str:
        first = "İ" if lang == "tr" and text[0] == "i" else text[0].upper()
        return first + text[1:] + "."

    return {"minor": capital(f"{arg['antecedent'][lang]}, {arg['consequent'][lang]}"), "major": second,
            "conclusion": capital(arg["conclusion"][lang])}


def get_question(question_id: str, school: str = "shamsiyya_gelenbevi") -> dict[str, Any]:
    q = next((q for q in QUESTIONS if q["id"] == question_id), None)
    if q is None:
        raise KeyError(question_id)
    args = []
    for a in q["arguments"]:
        r = evaluate_argument(a, school)
        item = {**a, "source": _with_source(a["source"]), "result": r}
        if a["kind"] == "hamli":
            item["result"]["weaker_premises"] = weaken_premises(a, school)
            s, m, p = ({lang: a[k][lang] for lang in ("tr", "en")} for k in "SMP")
            order = {1: ((s, m), (m, p)), 2: ((s, m), (p, m)), 3: ((m, s), (m, p)), 4: ((m, s), (p, m))}[a["figure"]]
            item["sentences"] = {lang: {
                "minor": sentence(a["minor_form"], order[0][0][lang], order[0][1][lang], a["minor_modality"], lang),
                "major": sentence(a["major_form"], order[1][0][lang], order[1][1][lang], a["major_modality"], lang),
                "conclusion": sentence(r["conclusion_form"], s[lang], p[lang], r["conclusion_modality"], lang) if r["productive"] else None,
            } for lang in ("tr", "en")}
        else:
            item["sentences"] = {lang: _conditional_sentences(a, lang) for lang in ("tr", "en")}
        args.append(item)
    return {
        **q, "chapter": next(c for c in CHAPTERS if c["id"] == q["chapter"]),
        "positions": [{**p, "source": _with_source(p["source"])} for p in q["positions"]],
        "arguments": args,
        "objections": [{**o, "source": _with_source(o["source"]), "reply_source": _with_source(o["reply_source"])} for o in q["objections"]],
        "modern": {**q["modern"], "source": _with_source(MODERN)},
        "note": STATUS_NOTE, "school": school,
    }


def list_questions() -> list[dict[str, Any]]:
    return [{**c, "questions": [{"id": q["id"], "title": q["title"]} for q in QUESTIONS if q["chapter"] == c["id"]]} for c in CHAPTERS]
