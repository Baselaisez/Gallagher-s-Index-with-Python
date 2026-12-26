#!/usr/bin/env python3
"""v493-EMS — the sheet a hoca reads the new sittings from: python3 tools/authoring/hoca_ems493.py  -> content/lessons/hoca-ems493.md

Written out of content/lessons491.json every time, never by hand: what stands here is what stands in the lesson. Days 3, 8, 9 and 10 of the plan, and the review of days 1 to 3."""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "tools"))
import lessons491 as L  # noqa: E402

NEW = ["e6", "e7", "e8"] + [f"{t}{i}" for t in "mz" for i in range(1, 6)]
OPEN = """1. **Sıra.** Şahıslar mutarrıfa cetvelinin sırasıyla verildi (önce orada olmayanlar, sonra karşındakiler, en sonda konuşan); bir derste iki ya da üç yeni şekil var. Medresede on dördü bir arada ezberletilir: beşe bölmek sizce doğru mu?
2. **Tekrar dersi.** «On dört kelime bir arada» dersi ilk üç günün kelimelerini tek sırada söyletir. Sıra: نَصَرَ يَنْصُرُ نَصْرًا فَهُوَ نَاصِرٌ وَذَاكَ مَنْصُورٌ لَمْ يَنْصُرْ لَمَّا يَنْصُرْ مَا يَنْصُرُ لَا يَنْصُرُ لَنْ يَنْصُرَ لِيَنْصُرْ لَا يَنْصُرْ اُنْصُرْ لَا تَنْصُرْ. Eksik ya da yeri yanlış olan var mı?
3. **Müşterek şekiller.** تَنْصُرُ (هِيَ / أَنْتَ) ve تَنْصُرَانِ (هُمَا / أَنْتُمَا) her zaman zamiriyle yazıldı. نَصَرْتُمَا ve تَنْصُرَانِ için «karşındaki iki kişi» dendi; erkek-kadın ayrımı yapılmadı.
4. **Emrin baş harfi.** Kaide şöyle verildi: muzârinin orta harfi ötreyse elif ötreli, değilse esreli okunur. Vasıl halinde düştüğü bu derste söylenmedi.
5. **Türkçe karşılıklar.** Emr-i gâib için «yardım etsin», nehy-i gâib için «yardım etmesin», nehy-i hâzır için «yardım etme» dendi. Muzâri kaidelerde ve sorularda geniş zamanla çevrildi («açarlar»); küçük hikâyelerde yerine göre şimdiki zamanla («açıyor»). Bir şeklin ikisini de anlattığı derste ayrıca söylenmedi: söylenmeli mi?
6. **Adlar.** Kitaplardaki adlar yalnız ders sonunda, «Kitaplardaki adları» altında duruyor. Yanlış ya da eksik ad var mı?
7. **Hikâyeler.** «Yağmur Günü», «Taş ile Kuzu», «Kapı» bizim yazdığımız küçük metinlerdir; hiçbir kitaptan alınmadı. Arapçası tabiî mi?
8. **«Hikâyede bul» satırları** raftaki metinlerden alındı; âyet ya da hadis seçilmedi.
"""


def form(p):   # one line of the rule or of the worked rows, without the marks that colour it
    p = p if isinstance(p[0], list) else [p]
    return re.sub(r"[\[\]]", "", " ".join(x[0] for x in p))


def answer(q):
    if q["k"] == "order": return " ← ".join(q["items"])
    one = lambda o: o if isinstance(o, str) else " ".join(filter(None, [o.get("ar"), o["tr"]]))
    return f"**{one(q['opts'][q['right']])}** · öteki seçenekler: " + " / ".join(one(o) for i, o in enumerate(q["opts"]) if i != q["right"])


def question(i, q):
    line = ""
    if q.get("ar"): line = " ".join("(……)" if q.get("gap") == j else x[0] for j, x in enumerate(q["ar"]))
    return f"{i}. {q['ask']['tr']}" + (f"  \n   {line}" if line and line not in q["ask"]["tr"] else "") + f"  \n   Cevap: {answer(q)}  \n   Söylenen: {q['tell']['tr']}"


def main():
    D = json.loads((ROOT / "content/lessons491.json").read_text(encoding="utf-8")); R = L.resolved(D); S = {s["id"]: s for u in R["units"] for s in u["sittings"]}
    days = sorted({s["day"] for s in S.values() if s.get("day")})
    o = ["# Hocaya okuma sayfası: Emsile yolunun yeni dersleri", "",
         "Bu dersler bizim cümlelerimizdir; Emsile'nin ya da Binâ'nın metni değildir. Yalnız sıra ve adlar medresedeki sıraya uyar. Durum: **hoca onayı bekliyor**. Bu sayfa derslerin dosyasından kendiliğinden yazılır (`tools/authoring/hoca_ems493.py`); burada ne varsa derste de o vardır. Yanlış gördüğünüz satırın ders adını ve numarasını yazmanız yeter.", "",
         f"Yeni ders: {len(NEW)}. 14 günlük yolun hazır günleri: {', '.join(map(str, days))}.", "", "## Size sorduklarımız", "", OPEN]
    for sid in NEW:
        s = S[sid]; T = s["tale"]; name = (T.get("t") or {}).get("tr")
        o += [f"## {sid} · {s['tr']}" + (f" ({s['day']}. gün)" if s.get("day") else ""), "", f"**Okunan parça**: {name + ' (bizim)' if name else T['st']}", ""]
        o += [f"- {' '.join(w[0] for w in z['w'])}  \n  {z['tr']}" for z in T["sens"]]
        o += ["", f"**Kaide**: {s['rule']['tr']}  ", "Örnek: " + " · ".join(map(form, s["rule"]["ar"])), "", "**Söyletilen**:"]
        o += [f"- {w['tr']}  \n  {' · '.join(map(form, w['ar']))}" for w in s["worked"]]
        if s.get("table"): o += ["", "**Cetvel**: " + " · ".join(f"{a} ({c[0]})" for a, c in zip(s["table"]["rows"], s["table"]["say"]))]
        o += ["", "**Baştaki tekrar soruları** (önceki derslerden):"] + [question(i + 1, q) for i, q in enumerate(s["recall"])]
        o += ["", "**Sorular**:"] + [question(i + 1, q) for i, q in enumerate(s["qs"])]
        f = s["find"]; o += ["", f"**Hikâyede bul** ({f['st']}, bölüm {f['ch']}, {f['id']}): {f['ask']['tr']}  ", f"{' '.join(w[0] for w in f['w'])}  ", f"{f['tr']}  ", f"Cevap: {' · '.join(f['w'][i][0].rstrip('.!؟،:') for i in f['ok'])}. {f['tell']['tr']}"]
        o += ["", f"**Hocana söyle**: {s['say']['tr']}  ", "**Kitaplardaki adları**: " + " · ".join(f"{t['ar']} ({t['tr']})" for t in s["terms"]), "", "Hocanın notu: ……………………………………………………", ""]
    p = ROOT / "content/lessons/hoca-ems493.md"; p.parent.mkdir(exist_ok=True); p.write_text("\n".join(o), encoding="utf-8"); print(p, len(o), "lines")


if __name__ == "__main__":
    main()
