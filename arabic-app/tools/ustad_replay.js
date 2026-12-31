#!/usr/bin/env node
/* (v491-UST) the replay bench of Qissa Ustadh: the talks below are played through Ustad491.turn on the built page, in Turkish and in English.
     node tools/ustad_replay.js            play them and compare; exit 1 with the lines that differ
     node tools/ustad_replay.js --print    the talks as plain text, for a teacher to read
     node tools/ustad_replay.js --write    play them and write tools/ustad_talks.txt again: READ the difference before committing it, the file is the promise
   Two promises per talk. `want` is written by hand: which step each turn is, what governs, and how surely it speaks. tools/ustad_talks.txt holds every line word for word.
   A talk: [name, word "story/chapter/sentence/word" or a lesson's question, what the learner taps, want]. The first turn is always the question; "+" is the right answer of the question on the table, "-" a wrong one not yet given; "!x" as the first tap means that the
   lesson has already heard the wrong answer x and calls turn() with it.
   Steps: ask:OFFICE · hint:GOVERNOR · yes:TIER · tell:TIER · after a telling pair:KIND:OFFICE (two words, which holds that office; the right one is «b») · next:OFFICE (a word of another office) · like:OFFICE (the same office: a lesson's own like question, or nothing else left) · close · end · endAsk · open · ruling · none */
"use strict";
const fs = require("fs"), path = require("path"), ROOT = path.join(__dirname, ".."), FILE = path.join(__dirname, "ustad_talks.txt");
const J = "jumal-al-tadrib/";
// a lesson's own questions (the shape drs491 sends): its hint and its telling are used, not the frames
const L = (ask, ok, no, hint, tell, like) => ({ ask: { tr: ask[0], en: ask[1] }, options: [{ id: "a", tr: ok[0], en: ok[1], ok: true }, ...no.map((x, i) => ({ id: "bcd"[i], tr: x[0], en: x[1] }))], hint: { tr: hint[0], en: hint[1] }, tell: { tr: tell[0], en: tell[1] }, like });
const L2 = L(["يَنْصُرُ: bu işi kim yapıyor?", "يَنْصُرُ: who does this?"], ["o (erkek)", "he"], [["o (kadın)", "she"], ["ben", "I"]], ["Baştaki harfe bak: يَـ", "Look at the first letter: يَـ"], ["Baştaki يَـ «o (erkek)» demektir.", "The يَـ at the front means «he»."]);
const L1 = L(["نَصَرَتْ: bu işi kim yaptı?", "نَصَرَتْ: who did this?"], ["o (kadın)", "she"], [["o (erkek)", "he"], ["sen", "you"]], ["Sondaki harfe bak: تْ", "Look at the last letter: تْ"], ["Sondaki تْ «o (kadın)» demektir.", "The تْ at the end means «she»."], L2);
const LT = L(["نَصَرَ geçmiş mi, şimdi mi?", "نَصَرَ: past or present?"], ["geçmiş", "past"], [["şimdi", "present"]], ["Başında يَـ var mı?", "Is there a يَـ at its front?"], ["Başında bir ek yok, sonu üstün: geçmiş zaman.", "Nothing is added at its front and it ends in a: the past."]);
const TALKS = [
  // ── right at once
  ["the doer, right at once", J + "1/s6/1", ["fail", "done"], "ask:fail yes:certain end"],
  ["the object, right at once: the frame proves it", J + "1/s6/2", ["maful", "done"], "ask:maful yes:certain end"],
  ["an object no proof reaches, right at once: the note is named, not the rule", "al-ghurab-wa-al-thalab/2/s1/2", ["maful", "done"], "ask:maful yes:likely end"],
  ["after a jarr letter, right at once", J + "1/s6/4", ["majrur", "done"], "ask:majrur yes:certain end"],
  ["a verb after لَمْ, right at once", J + "1/s7/1", ["jazm", "done"], "ask:jazm yes:certain end"],
  ["a verb after لَنْ, right at once", "al-qird-wa-al-sunduq/2/s3/3", ["nasb", "done"], "ask:nasb yes:certain end"],
  ["the second of two nouns, right at once", "kalila-10-al-haqq/1/s1/4", ["mudafIlayh", "done"], "ask:mudafIlayh yes:certain end"],
  ["the noun the sentence is about, right at once", J + "2/s5/2", ["mubtada", "done"], "ask:mubtada yes:likely end"],
  ["what is said of it, right at once", J + "2/s1/1", ["khabar", "done"], "ask:khabar yes:likely end"],
  ["a joined letter, right at once", "qisas-al-nabiyyin-1/13/s23/2", ["majrur", "done"], "ask:majrur yes:certain end"],
  // ── wrong once, then right: helped
  ["the doer, wrong then right", J + "1/s8/1", ["majrur", "fail", "done"], "ask:fail hint:خَرَجَ yes:certain end"],
  ["the object, wrong then right", J + "1/s7/3", ["fail", "maful", "done"], "ask:maful hint:يَكْتُبْ yes:certain end"],
  ["an object no proof reaches, wrong then right", "al-qird-wa-al-sunduq/1/s1/2", ["fail", "maful", "done"], "ask:maful hint:وَجَدَ yes:likely end"],
  ["after a jarr letter, wrong then right", "kalila-04-al-ghurab-wa-al-hayya/1/s6/3", ["fail", "majrur", "done"], "ask:majrur hint:إِلَى yes:certain end"],
  ["after لَمْ, wrong then right", "rihla-07-al-jalid/1/s3/5", ["nasb", "jazm", "done"], "ask:jazm hint:لَمْ yes:certain end"],
  ["after لَنْ, wrong then right", "al-ghurab-wa-al-thalab/4/s2/4", ["bare", "nasb", "done"], "ask:nasb hint:لَنْ yes:certain end"],
  ["two nouns, wrong then right", "qisas-al-nabiyyin-1/22/s5/6", ["majrur", "mudafIlayh", "done"], "ask:mudafIlayh hint:كَثْرَةِ yes:certain end"],
  ["a joined letter, wrong then right", "qisas-al-nabiyyin-2/23/s1/6", ["mudafIlayh", "majrur", "done"], "ask:majrur hint:بِ yes:certain end"],
  ["the same wrong answer twice is one miss", J + "1/s6/1", ["maful", "maful", "fail", "done"], "ask:fail hint:سَمِعَ hint:سَمِعَ yes:certain end"],
  // ── wrong twice: it tells, and then asks what the first answer does not pass: a pair, or a word of another office
  ["the object, wrong twice, the next one right", J + "1/s6/2", ["fail", "majrur", "+", "done"], "ask:maful hint:سَمِعَ tell:certain+pair:verb:fail yes:certain end"],
  ["the doer, wrong twice, the next one right", J + "1/s6/1", ["maful", "majrur", "+", "done"], "ask:fail hint:سَمِعَ tell:certain+pair:verb:maful yes:certain end"],
  ["after a jarr letter, wrong twice, the next one right", "al-ghurab-wa-jaruh/2/s1/6", ["fail", "mudafIlayh", "+", "done"], "ask:majrur hint:فِي tell:certain+next:fail yes:certain end"],
  ["after لَمْ, wrong twice, the next one from another story", J + "1/s7/1", ["nasb", "bare", "+", "done"], "ask:jazm hint:لَمْ tell:certain+next:nasb yes:certain end"],
  ["after لَنْ, wrong twice", "musa-wal-khadir/2/s6/5", ["jazm", "bare", "+", "done"], "ask:nasb hint:لَنْ tell:certain+next:jazm yes:certain end"],
  ["two nouns, wrong twice", "kalila-03-al-thawr-al-sadiq/1/s5/5", ["maful", "majrur", "+", "done"], "ask:mudafIlayh hint:كُلَّ tell:certain+next:majrur yes:certain end"],
  ["the noun spoken of, wrong twice", J + "2/s5/2", ["maful", "majrur", "+", "done"], "ask:mubtada hint: tell:likely+next:mudafIlayh yes:certain end"],
  ["what is said, wrong twice", J + "2/s1/1", ["maful", "mudafIlayh", "+", "done"], "ask:khabar hint: tell:likely+next:mudafIlayh yes:certain end"],
  ["a joined letter, wrong twice", "qisas-al-nabiyyin-1/13/s23/2", ["fail", "mudafIlayh", "+", "done"], "ask:majrur hint:لِ tell:certain+pair:jarr:mudafIlayh yes:certain end"],
  ["wrong twice, the next one wrong once, then right", J + "1/s6/2", ["fail", "majrur", "-", "+", "done"], "ask:maful hint:سَمِعَ tell:certain+pair:verb:fail tell:certain+pair:verb:maful yes:certain end"],
  ["everything wrong: three words, then enough, and to the teacher", J + "1/s6/2", ["fail", "majrur", "-", "-", "done"], "ask:maful hint:سَمِعَ tell:certain+pair:verb:fail tell:certain+pair:verb:maful tell:certain+close endAsk"],
  // ── every wrong choice has its own reply: sixteen cells, and the two of a jarr letter joined to its word (v494-CEV)
  ["fail, taken for maful", "al-qird-wa-al-sunduq/1/s2/1", ["maful", "+", "done"], "ask:fail hint:* yes:* end"],
  ["fail, taken for majrur", "sahl-qamis-al-sariq/1/s6/1", ["majrur", "+", "done"], "ask:fail hint:* yes:* end"],
  ["maful, taken for fail", "sahl-al-sabi-wa-al-taam/1/s7/3", ["fail", "+", "done"], "ask:maful hint:* yes:* end"],
  ["maful, taken for majrur", "sahl-al-kabsh-wa-al-kalb/1/s1/2", ["majrur", "+", "done"], "ask:maful hint:* yes:* end"],
  ["majrur, taken for fail", "musa-wa-firawn/6/s1/4", ["fail", "+", "done"], "ask:majrur hint:* yes:* end"],
  ["majrur, taken for mudafIlayh", "sahl-al-far-wa-al-sinnawr/1/s4/4", ["mudafIlayh", "+", "done"], "ask:majrur hint:* yes:* end"],
  ["mudafIlayh, taken for majrur", "kalila-04-al-ghurab-wa-al-hayya/1/s8/4", ["majrur", "+", "done"], "ask:mudafIlayh hint:* yes:* end"],
  ["mudafIlayh, taken for maful", "sahl-al-sabi-wa-al-taam/1/s1/3", ["maful", "+", "done"], "ask:mudafIlayh hint:* yes:* end"],
  ["mubtada, taken for maful", "zaman-sulaym-wa-al-qalam/1/s10/0", ["maful", "+", "done"], "ask:mubtada hint:* yes:* end"],
  ["mubtada, taken for majrur", "jumal-al-tadrib/2/s3/0", ["majrur", "+", "done"], "ask:mubtada hint:* yes:* end"],
  ["khabar, taken for maful", "kalila-06-al-batta-wa-al-najm/1/s4/3", ["maful", "+", "done"], "ask:khabar hint:* yes:* end"],
  ["khabar, taken for mudafIlayh", "sahl-nakhlat-urqub/1/s2/5", ["mudafIlayh", "+", "done"], "ask:khabar hint:* yes:* end"],
  ["jazm, taken for nasb", "sulayman-wa-al-hudhud/4/s8/1", ["nasb", "+", "done"], "ask:jazm hint:* yes:* end"],
  ["jazm, taken for bare", "qisas-al-nabiyyin-1/15/s11/3", ["bare", "+", "done"], "ask:jazm hint:* yes:* end"],
  ["nasb, taken for jazm", "al-qird-wa-al-sunduq/2/s3/3", ["jazm", "+", "done"], "ask:nasb hint:* yes:* end"],
  ["nasb, taken for bare", "musa-wal-khadir/3/s5/3", ["bare", "+", "done"], "ask:nasb hint:* yes:* end"],
  ["a joined letter: majrur, taken for fail", "qisas-al-nabiyyin-1/13/s23/2", ["fail", "+", "done"], "ask:majrur hint:لِ yes:certain end"],
  ["a joined letter: majrur, taken for mudafIlayh", "qisas-al-nabiyyin-1/13/s23/2", ["mudafIlayh", "+", "done"], "ask:majrur hint:لِ yes:certain end"],
  // ── «tell me» at once
  ["the object, told at once", J + "1/s6/2", ["tell", "+", "done"], "ask:maful tell:certain+pair:verb:fail yes:certain end"],
  ["the doer, told at once", J + "1/s8/1", ["tell", "+", "done"], "ask:fail tell:certain+pair:verb:maful yes:certain end"],
  ["after a jarr letter, told at once", J + "1/s6/4", ["tell", "+", "done"], "ask:majrur tell:certain+next:fail yes:certain end"],
  ["after لَمْ, told at once", "al-asad-wa-al-arnab/1/s2/5", ["tell", "+", "done"], "ask:jazm tell:certain+next:nasb yes:certain end"],
  ["after لَنْ, told at once", "sahib-al-jannatayn/2/s2/6", ["tell", "+", "done"], "ask:nasb tell:certain+next:jazm yes:certain end"],
  ["two nouns, told at once", "dhu-al-qarnayn-wa-al-sadd/1/s4/12", ["tell", "+", "done"], "ask:mudafIlayh tell:certain+next:majrur yes:certain end"],
  ["told after one hint", J + "1/s6/1", ["maful", "tell", "+", "done"], "ask:fail hint:سَمِعَ tell:certain+pair:verb:maful yes:certain end"],
  ["told three times", J + "1/s6/1", ["tell", "tell", "tell", "done"], "ask:fail tell:certain+pair:verb:maful tell:certain+pair:verb:fail tell:certain+close endAsk"],
  // ── a doer that does nothing
  ["مَاتَ الثَّوْرُ: «in that state», not «does it»", "kalila-10-al-haqq/1/s3/2", ["maful", "fail", "done"], "ask:fail hint:مَاتَ yes:certain end"],
  ["the string broke of itself", "sahl-jarrat-al-asal/", ["tell", "+", "done"], "ask:fail tell:certain+pair:word:maful yes:likely end", "fail certain انكسرت"],
  // ── the engine alone is not certain: it must not claim
  ["خَرَجَ الطُّلَّابُ مِنَ الدَّرْسِ: the letter right before it proves it", J + "1/s8/3", ["majrur", "done"], "ask:majrur yes:certain end"],
  ["مِنَ الدَّرْسِ told", J + "1/s8/3", ["tell", "+", "done"], "ask:majrur tell:certain+pair:word:maful yes:certain end"],
  // ── open: the note and the engine differ
  ["open: the object", "kalila-06-al-batta-wa-al-najm/1/s3/5", [], "open"],
  ["open: the doer after «to him»", "kalila-09-al-qurud-wa-al-nur/1/s6/2", [], "open"],
  ["open: the noun spoken of", "sahl-bair-habannaqa/1/s1/2", [], "open"],
  ["open: what is said", "rihla-05-al-dayf/1/s2/5", ["khabar"], "open open"],
  ["open: called by a lesson after a wrong answer", "sahl-al-hadid-wa-al-far/1/s9/2", ["!maful"], "open"],
  // ── no question at all
  ["a verse", "the first word of a verse", [], "none", "verse"],
  ["another verse, called after a wrong answer", "the last word of a verse", ["!maful"], "none", "verse2"],
  ["a ḥadīth", "deeds-are-by-intentions/", [], "none", "any"],
  ["God's name", "adam-wa-iblis/1/s1/1", [], "none"],
  ["a word beside God's name", "adam-wa-iblis/1/s1/2", [], "none"],
  ["an unseen ending (a word ending in alif)", "an unseen ending", [], "none", "unseen"],
  ["the vowel stands on a pronoun: يَدِهِ", "a pronoun's vowel", [], "none", "pronoun"],
  ["a past verb: its end is no case", J + "1/s6/0", [], "none"],
  ["a jarr letter: its end is no case", J + "1/s6/3", [], "none"],
  ["a predicate the note calls «khabar of something dropped»", "sahl-al-arnab-wa-al-dabb/1/s6/4", [], "none"],
  // ── a ruling
  ["a question of ruling", { ruling: true }, [], "ruling"],
  // ── a lesson's own questions
  ["a lesson, right at once", L1, ["a", "done"], "ask yes end"],
  ["a lesson, wrong then right", L1, ["b", "a", "done"], "ask hint yes end"],
  ["a lesson, wrong twice: its telling, then its like question", L1, ["b", "c", "a", "done"], "ask hint tell+like yes end"],
  ["a lesson, told at once", L1, ["tell", "b", "a", "done"], "ask tell+like hint yes end"],
  ["a lesson that heard the wrong answer itself", L1, ["!b", "a", "done"], "hint yes end"],
  ["a lesson with two choices and no like question", LT, ["b", "done"], "ask tell+close endAsk"],
  ["a word of a story in a lesson, after its wrong answer", J + "1/s6/2", ["!fail", "maful", "done"], "hint:سَمِعَ yes:certain end"],
  ["a word of a story in a lesson, after its right answer", J + "1/s6/1", ["!fail", "done"], "yes:certain end"],
  // ── «Cümleme bak» (v494-CUM): the first matter of a sentence the learner typed
  ["a typed sentence: the verb and its feminine doer, right at once", { slip: "شَرِبَ الْقِطَّةُ الْحَلِيبَ" }, ["f", "done"], "ask yes end"],
  ["a typed sentence: the noun after a jarr letter, wrong then right", { slip: "ذَهَبَ الْوَلَدُ إِلَى الْمَدْرَسَةُ" }, ["raf", "jarr", "done"], "ask hint yes end"],
  ["a typed sentence: «لَمْ» and a raised verb, wrong twice", { slip: "لَمْ يَكْتُبُ أَحْمَدُ الدَّرْسَ" }, ["u", "a", "done"], "ask hint tell+close endAsk"],
  ["a typed sentence: «لَنْ» and a past verb, told at once", { slip: "لَنْ نَجَحَ الْكَسُولُ" }, ["tell", "done"], "ask tell+close endAsk"],
  ["a typed sentence: a plural verb before its plural doer", { slip: "ذَهَبُوا الْأَوْلَادُ إِلَى الْحَدِيقَةِ" }, ["p", "s", "done"], "ask hint yes end"],
  ["a typed sentence: a singular verb after its plural subject", { slip: "النَّاسُ يَعْمَلُ كُلَّ يَوْمٍ" }, ["y", "done"], "ask yes end"],
  ["a typed sentence: the adjective and its feminine noun, without vowels", { slip: "رأيت البنت الصغير" }, ["f", "done"], "ask yes end"],
  ["a typed sentence: the khabar and a plural of things", { slip: "الْكُتُبُ جَدِيدٌ" }, ["f", "done"], "ask yes end"],
  ["a typed sentence: the pointing word", { slip: "هٰذَا سَيَّارَةٌ جَدِيدَةٌ" }, ["m", "f", "done"], "ask hint yes end"],
  ["a typed sentence: the pronoun and the verb", { slip: "نَحْنُ أَسْكُنُ فِي إِسْطَنْبُولَ" }, ["n", "done"], "ask yes end"],
  ["a typed sentence: a verb that needs its letter", { slip: "يَذْهَبُ أَحْمَدُ الْجَامِعَةَ" }, ["l", "done"], "ask yes end"],
  ["a typed sentence: «أُحِبُّ» wants «أَنْ»", { slip: "أُحِبُّ أَقْرَأُ الْقِصَصَ" }, ["tell", "done"], "ask tell+close endAsk"],
  ["a typed sentence: the order of the words is no mistake", { slip: "أَنَا الْكِتَابَ قَرَأْتُ" }, ["w", "done"], "ask yes end"],
  ["a typed sentence: an ending the vowelling rules read otherwise", { slip: "كَتَبَ الْوَلَدَ الدَّرْسَ" }, ["raf", "done"], "ask yes end"],
];
// plays every talk in the page; run by the suite too (tools/smoke_test.js, «v491-UST talks»)
function play(TALKS) {
  const find = (at, how) => { if (at && at.slip) return Cumle494.first(at.slip); if (typeof at !== "string") return at; const [a, b, c, d] = at.split("/"); if (!how) return { st: a, ch: +b, sen: c, ti: +d }; const all = function* (only) { for (const st of STORIES) if (st.level <= 3 && (!only || st.id === a)) for (const ch of st.chapters) for (const sen of ch.sentences) for (let ti = 0; ti < sen.tokens.length; ti++) yield { st, ch, sen, ti, tok: sen.tokens[ti] }; }, r = x => ({ st: x.st.id, ch: chN(x.ch), sen: x.sen.id, ti: x.ti }), S = x => Olgu491.S(x);
    if (how === "verse" || how === "verse2") { for (const x of all()) { const V = Verse379.ids(x.st, x.ch); if (V && V.has(x.sen.id) && x.sen.tokens.length > 4 && /مرفوع|مجرور|منصوب/.test(S((x.tok.irab || {}).ar)) && (how === "verse" || x.ti === x.sen.tokens.length - 1)) return r(x); } return null; }
    if (how === "any") { const st = STORIES.find(s => s.id === a), ch = st.chapters[0], sen = ch.sentences[0]; return { st: a, ch: chN(ch), sen: sen.id, ti: 1 }; }
    if (how === "unseen") { for (const x of all()) if (/[اى]$/.test(S(x.tok.s.full)) && /^فاعل/.test(S((x.tok.irab || {}).ar))) return r(x); return null; }
    if (how === "pronoun") { for (const x of all()) if (S(x.tok.s.full) === "يده" && /مضاف إليه/.test(S((x.tok.irab || {}).ar))) return r(x); return null; }
    const [o, tier, g] = how.split(" "); for (const x of all(true)) { const f = Olgu491.of(x.tok, x.sen, x); if (f && f.office === o && f.tier === tier && (!g || S(f.governor).includes(g))) return r(x); } return null; };
  const sen = r => { const a = r && r.st && Ustad491.at(r); return a ? a.sen.tokens.map((t, i) => (i === a.ti ? "[" + t.s.full + "]" : t.s.full) + (t.punctAfter || "")).join(" ") : ""; };
  Ustad491.met = false; return TALKS.map(([name, at, taps, want, how]) => { const item = find(at, how), out = { name, want, at: item && item.st ? [item.st, item.ch, item.sen, item.ti].join("/") : "", sen: sen(item), turns: [] }; if (!item) { out.got = "NO SUCH WORD"; return out; }
    let state = null, t; const code = (t, before) => { if (!t) return "none"; const s = t.state, D = Ustad491.data().fixed; if (t.text === D.open) return "open"; if (t.text === D.ruling) return "ruling"; if (t.text === D.end) return "end"; if (t.text === D.endAsk) return "endAsk"; const word = r => { const a = r && Ustad491.at(r); return a && Olgu491.of(a.tok, a.sen, a); }, w = word(s.cur), b = word(before && before.cur) || w, c = (k, v) => k + (w ? ":" + v : "");
      return t.told ? c("tell", b && b.tier) + "+" + (t.ask ? s.pair ? `pair:${s.pair.k}:${w.office}` : c(w && b && w.office !== b.office ? "next" : "like", w && w.office) : "close") : t.ok === true ? c("yes", w && w.tier) : t.ok === false ? c("hint", w && w.governor) : c("ask", w && w.office); };
    const step = (g, st0) => { if (g === "+" || g === "-") { const a = Ustad491.at(st0.cur), f = Olgu491.of(a.tok, a.sen, a); g = st0.pair ? (g === "+" ? "b" : "a") : g === "+" ? f.office : Ustad491.NOT[f.office].find(o => !st0.tried.includes(o)); } const before = st0 && JSON.parse(JSON.stringify(st0)); t = Ustad491.turn(item, g, st0); out.turns.push({ tap: g, code: code(t, before), text: t && t.text, source: t && t.source, sen: t && t.sen ? sen(t.sen) : "", ask: t && t.ask, options: t && t.options, helped: !!(t && t.state.helped), plain: !t || JSON.stringify(JSON.parse(JSON.stringify(t.state))) === JSON.stringify(t.state) }); state = t && t.state; };
    const q = taps.slice(); if (q[0] && q[0][0] === "!") step(q.shift().slice(1), null); else step(null, null); for (const g of q) step(g, state);
    out.got = out.turns.map(x => x.code).join(" "); return out; });
}
const ok = t => { const w = t.want.split(" "), g = t.got.split(" "); return w.length === g.length && w.every((x, i) => x === g[i] || (x.endsWith("*") && g[i].startsWith(x.slice(0, -1)))); };
const print = R => R.map((t, i) => { const lines = [`${i + 1}. ${t.name}${t.at ? "  (" + t.at + ")" : ""}`]; if (t.sen) lines.push("   " + t.sen); for (const l of ["tr", "en"]) { lines.push("   — " + l.toUpperCase()); for (const x of t.turns) { if (x.tap) { const o = x.tapped && x.tapped[l]; lines.push("     > " + (o || x.tap)); } if (x.code === "none") { lines.push("     (no question, no button)"); continue; } if (x.text && x.text[l]) lines.push("     " + x.text[l]); if (x.source) lines.push("     (" + x.source[l] + ")"); if (x.sen) lines.push("     " + x.sen); if (x.ask) lines.push("     " + x.ask[l]); if (x.ask) lines.push("       " + x.options.map(o => "[" + o[l] + "]").join(" ")); } } return lines.join("\n"); }).join("\n\n") + "\n";
// what the learner tapped, in his language: the option of the turn before
const named = R => { for (const t of R) t.turns.forEach((x, i) => { const p = t.turns[i - 1]; x.tapped = (p && p.options && p.options.find(o => o.id === x.tap)) || null; }); return R; };
// the rules every line keeps, whatever it says
function rules(R) { const bad = []; for (const t of R) t.turns.forEach((x, i) => { for (const l of ["tr", "en"]) { const s = x.text && x.text[l] || "", at = `${t.name} · turn ${i + 1} · ${l}: `; if (/undefined|null|\{[A-Z]+\}/.test(s + (x.ask ? x.ask[l] : ""))) bad.push(at + "an empty slot: " + s); const n = s.replace(/Bu cümlenin i'rab notundan\. Hoca onayı bekliyor\.|From this sentence's iʿrāb note\. It awaits a teacher's approval\./, "S.").split(/[.!?](?=\s|$)/).filter(y => y.trim()).length; if (n > 3 || (n > 2 && !/^(Evet|Bu değil|Yes|Not this one)\./.test(s))) bad.push(at + n + " sentences: " + s); if ((x.ask ? (x.ask[l].match(/\?/g) || []).length : 0) > 1) bad.push(at + "two questions"); if (/[Kk]itapta böyle|[Mm]ükemmel|[Hh]arika|[Aa]ferin|[Pp]erfect|[Gg]reat/.test(s)) bad.push(at + s); }
    // (v494-CEV) the reply to a wrong office speaks of that choice, not of his thought, and never goes from the ending to the office
    if (/^hint:/.test(x.code) && x.text) { if (!/ dersen, |Ama cer hâli doğru/.test(x.text.tr) || !/If you say |But the case is right/.test(x.text.en)) bad.push(t.name + ": no reply of its own: " + x.text.tr); if (/karıştır|sand[ıi]|zannet|kesre|fetha|damme|sükûn/i.test(x.text.tr) || /confus|mix|you thought|kasra|fatḥa|ḍamma|sukūn/i.test(x.text.en)) bad.push(t.name + ": his thought, or an ending as the reason: " + x.text.tr); }
    if (/yes:|tell:/.test(x.code)) { const tier = /certain/.test(x.code) ? "certain" : "likely", s = x.text.tr; if ((tier === "certain") !== /Kaide bunu gösteriyor\./.test(s) || (tier === "likely") !== /Hoca onayı bekliyor\./.test(s)) bad.push(t.name + ": " + tier + " is not said: " + s); } if (!x.plain) bad.push(t.name + ": the state is no plain data"); if (/hint|tell/.test(x.code) && !x.helped) bad.push(t.name + ": helped is not marked"); if (i === t.turns.length - 1 && /^yes/.test((t.turns.slice(-2)[0] || {}).code || "") && t.turns.length === 3 && !t.turns[0].tap && x.helped) bad.push(t.name + ": helped is marked on an answer given alone"); }); return bad; }
module.exports = { TALKS, play, ok, print, named, rules, FILE };
if (require.main === module) (async () => { const { chromium } = require("playwright-core"), b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }), p = await b.newPage(), out = []; p.on("request", r => { if (!/^(file|data|blob):/.test(r.url())) out.push(r.url()); });
  await p.goto("file://" + path.join(ROOT, "prototype/reader.html"), { waitUntil: "load", timeout: 600000 }); await p.waitForFunction(() => typeof Ustad491 !== "undefined" && typeof STORIES !== "undefined" && STORIES.length > 10, null, { timeout: 600000 });
  const R = named(await p.evaluate(play, TALKS)); await b.close(); const txt = print(R), arg = process.argv[2]; if (arg === "--print") { console.log(txt); return; } if (arg === "--write") fs.writeFileSync(FILE, txt);
  const bad = R.filter(t => !ok(t)).map(t => `${t.name}\n    want ${t.want}\n    got  ${t.got}`).concat(rules(R)); const was = fs.existsSync(FILE) ? fs.readFileSync(FILE, "utf8") : ""; if (was !== txt) { const a = was.split("\n"), c = txt.split("\n"), i = c.findIndex((x, k) => x !== a[k]); bad.push(`the lines differ from ${FILE} at line ${i + 1}:\n    was ${a[i]}\n    now ${c[i]}`); } if (out.length) bad.push("a request left the page: " + out.join(" "));
  console.log(`ustad_replay: ${R.length} talks, ${R.reduce((n, t) => n + t.turns.length, 0)} turns, two languages · ${bad.length ? "FAIL\n" + bad.join("\n") : "ok"}`); process.exit(bad.length ? 1 : 0); })().catch(e => { console.error(e); process.exit(1); });
