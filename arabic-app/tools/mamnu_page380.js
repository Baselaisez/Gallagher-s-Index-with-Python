// v380-OOP — the page side of «the diptote's twin agrees» (tools/mamnu_agree380.py; qissa_core/core_grammar/nahw/mamnu380.py, jam380.py, sifa380.py).
// MamnuEngine.verdict on every written word of the shelf and of its glossaries (the kanal* stories left out of the QUESTIONS), under the options its
// callers use. JSON lines:
//   head      the page's lists (causes, exits, names, the plural's shapes) and the lexicon index's size
//   c         a book example [word, options] handed in
//   q         [word, {} , {propn: true}, {propn: false}] · x  [word, options, answer]: words bare or re-voiced; mudaf, rubba, wasf, pos, root
//   sub       [word, JamEngine.recognize, SifaEngine.classify, DabtEngine.lex] · sg  SignEngine.classify on every token, the options as SignEngine.audit builds them
//   vouch     what MamnuEngine.verbVouch answered · codes  the distinct verdicts the numbers stand for, with explain() in both languages
//   node tools/mamnu_page380.js OUT.jsonl [BOOK.json]      (with no BOOK.json: the examples the fixture already holds, so a remake keeps them)
const fs = require('fs'), path = require('path');
const ASK = (book) => { const t0=Date.now(), OUT=[], L=x=>OUT.push(JSON.stringify(x));
  const VOUCH=new Map(), vv0=MamnuEngine.verbVouch; MamnuEngine.verbVouch=function(s){ const r=vv0.call(this,s); VOUCH.set(String(s),!!r); return r; };
  const code=v=>v===null?null:[(v.causes||[]).join('+'),v.barred?1:0,v.sure?1:0,v.exit||'',v.mabni?1:0,v.jarr,v.propn===undefined?-1:(v.propn?1:0),v.unsureWazn?1:0].join('|');
  const CODES=new Map(), FIRST=[]; const C=v=>{const k=code(v); if(k===null) return -1; let n=CODES.get(k); if(n===undefined){n=CODES.size;CODES.set(k,n);FIRST.push([n,k,{en:MamnuEngine.explain(v,'en'),tr:MamnuEngine.explain(v,'tr')}]);} return n;};
  const V=(w,o)=>{try{return C(MamnuEngine.verdict(w,o));}catch(e){return 'err:'+String(e.message).slice(0,40);}};
  L({head:1,CAUSE:MamnuEngine.CAUSE,EXIT:MamnuEngine.EXIT,FEM:[...MamnuEngine.FEM_NAMES],FOREIGN:[...MamnuEngine.FOREIGN],TARKIB:[...MamnuEngine.TARKIB],ADL:[...MamnuEngine.ADL_NUMBERS],index:RootFinder.nounIndex().size,pl:DabtEngine.plIndex().size,MUNTAHA:JamEngine.MUNTAHA.map(x=>[x.key,x.ar,x.re.source,x.sg]),SAMAI:Object.entries(SifaEngine.SAMAI195).map(([k,t])=>[k,t.rx.source,t.words]),MABNI:IrabSign.MABNI});
  /* the book examples */
  ((book && book.book) || book || []).forEach(([w,o])=>L({c:w,o,v:V(w,o||{})}));
  /* every written word of the shelf */
  const W=new Set(), GL=new Map(), SG=new Map(); let toksN=0;
  STORIES.forEach(st=>{ if(/^kanal/i.test(st.id)) return; const gl=st.glossary||{};
    Object.values(gl).forEach(e=>{ if(!e) return; String(e.lemma||'').split(/[()\s،]+/).filter(Boolean).forEach(l=>{ W.add(l); if(!/verb/.test(e.pos||'')) GL.set(l+'|'+(e.pos||'')+'|'+(e.root||''),[l,e.pos||'',e.root||'']); }); if(e.plural) String(e.plural).split(/[\/،,]/).forEach(p=>p.trim()&&W.add(p.trim())); });
    st.chapters.forEach(ch=>ch.sentences.forEach(sen=>{ const toks=sen.tokens||[]; toks.forEach((t,i)=>{ const w=(t.s||t.surface||{}).full||''; if(!w) return; W.add(w); toksN++;
      const ar=String((t.irab||{}).ar||'').normalize('NFC'); let a=null; try{a=ar?SignEngine.authored(ar):null;}catch(e){a=null;}
      const nx=toks[i+1], ge=gl[t.lex]||{};
      const opt={pos:t.pos,manqusHint:a?a.why:undefined,lex:t.lex,lemma:ge.lemma,plural:ge.plural,cell:t.cell?{tense:t.cell.tense}:t.cell,kase:a?a.kase:undefined,tags:t.grammar,next:nx?{w:(nx.s||nx.surface||{}).full||'',pos:nx.pos}:null,rhyme:!nx&&toks.some(x=>x.punctAfter==='•')};
      for(const k of Object.keys(opt)) if(opt[k]===undefined) delete opt[k];
      const k=JSON.stringify([w,opt]); if(!SG.has(k)) SG.set(k,[w,opt]); }); })); });
  const words=[...W]; L({info:'words',n:words.length,tokens:toksN,signs:SG.size,ms:Date.now()-t0});
  const tail=/[\u064B-\u0652]+$/;
  /* q lines: [w, {} , propn:true , propn:false] ; x lines: [w, opt, code] */
  let buf=[];const fl=()=>{if(buf.length){L({q:buf});buf=[];}};
  words.forEach((w,i)=>{ buf.push([w,V(w,{}),V(w,{propn:true}),V(w,{propn:false})]); if(buf.length>=2000) fl(); }); fl();
  L({info:'q',ms:Date.now()-t0});
  let xb=[];const X=(w,o)=>{xb.push([w,o,V(w,o)]); if(xb.length>=2000){L({x:xb});xb=[];}};
  const extra=new Set(); words.forEach(w=>{ const b=stripAr(w), s=w.replace(tail,''); if(!W.has(b)) extra.add(b); extra.add(s+'َ'); extra.add(s); extra.add(s.replace(/^(?:[وف]َ)(?=[^\u064B-\u0652]{1}.{3})/,'')); });
  extra.forEach(w=>X(w,{}));
  L({info:'extra',n:extra.size,ms:Date.now()-t0});
  words.forEach((w,i)=>{ if(i%3===0){ X(w,{mudaf:true}); X(w,{propn:true,rubba:true}); X(w,{wasf:true}); X(w,{wasf:false}); } });
  GL.forEach(([l,p,r])=>{ X(l,{pos:p,propn:p==='propn',root:r}); X(l,{pos:p,root:r}); if(!/^[اٱ]\W*ل/.test(l)) X('الْ'+l,{propn:p==='propn',root:r}); });
  if(xb.length)L({x:xb});
  L({info:'x',ms:Date.now()-t0});
  /* the engines it asks: the plural's, the adjective's, the lexicon behind its tail */
  let sb=[]; words.forEach(w=>{ let j=null,c=null,l=null; try{const z=JamEngine.recognize(w); j=z?[z.shape.key,z.sure?1:0,z.diptote?1:0,z.wholeSingular?1:0]:0;}catch(e){j='err';} try{const z=SifaEngine.classify(w); c=[z.wazn||'',(z.kinds||[]).join('+')];}catch(e){c='err';} try{const z=DabtEngine.lex(w); l=z?[z.lemma||'',z.pos||'',z.plural?1:0,(z.gloss&&z.gloss.en)||'']:0;}catch(e){l='err';}
    sb.push([w,j,c,l]); if(sb.length>=2000){L({sub:sb});sb=[];} }); if(sb.length)L({sub:sb});
  L({info:'sub',ms:Date.now()-t0});
  /* the sign's class of every token, the options as SignEngine.audit builds them */
  let gb=[]; SG.forEach(([w,o])=>{ let c; try{c=SignEngine.classify(w,Object.assign({},o)); c=c?{cls:c.cls,why:c.why,word:c.word,viaTag:c.viaTag,mamnu:c.mamnu}:null;}catch(e){c={err:1};} gb.push([w,o,c]); if(gb.length>=1000){L({sg:gb});gb=[];} }); if(gb.length)L({sg:gb});
  L({info:'sign',ms:Date.now()-t0});
  /* the verb's cell a rootless name is asked for */
  words.forEach(w=>{const b=stripAr(w).replace(/[^ء-ي]/g,''); if(/^[يتنأا]/.test(b)&&b.length>=4&&b.length<=5&&!/[ًٌٍ]/.test(w)) MamnuEngine.verbVouch(w);});
  L({vouch:[...VOUCH]}); L({codes:FIRST}); L({done:1,ms:Date.now()-t0});
  MamnuEngine.verbVouch=vv0; return OUT;
};
module.exports = { ASK };
if (require.main === module) (async () => {
  const { chromium } = require('playwright-core'), APP = path.resolve(__dirname, '..');
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }), p = await b.newPage();
  await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + path.join(APP, process.env.SMOKE_READER || 'prototype/reader.html'), { waitUntil: 'load', timeout: 600000 });
  await p.waitForFunction(() => typeof RootFinder !== 'undefined' && typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 600000, polling: 1000 });
  const lines = await p.evaluate(ASK, JSON.parse(fs.readFileSync(process.argv[3] || path.join(APP, 'qissa_core/tests/fixtures/mamnu380_page.json'), 'utf8')));
  fs.writeFileSync(process.argv[2], lines.join('\n') + '\n'); console.log(lines.length, 'lines'); await b.close();
})();
