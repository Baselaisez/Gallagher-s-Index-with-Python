#!/usr/bin/env python3
"""pubsplit.py <reader.html> <outdir> — the artifact copy of the reader: app-<hash>.js (the code, wave 150; named by its hash, v372-OPS) + data/d1–dN.js, the page keeps
the catalog and the skeleton and a loader that inserts the data scripts after one frame. Its __DATA_START__…__DATA_END__ block moved
into outdir/data/d1.js (const STORIES = first packages), d2.js… (STORIES.push(...)), dN.js (GRAMMAR, models, REF_GROUPS, the
ready call); each file < 15 MB; the page keeps everything else. The repository reader stays self-contained.
(wave 127) reads either a literal or a JSON.parse("…") embedding and writes literals; the data scripts follow the code script,
so the page's skeleton library paints before they parse. Publish with root=<outdir>, files={"data/d1.js": "data/d1.js", …}."""
import json,sys,os,subprocess,shutil,re,tempfile
src,out=sys.argv[1],sys.argv[2]
# (v372-SEC) QISSA_MINIFY=1 asks for the minified code (below): node and terser are checked FIRST, so a missing tool stops the build
# before anything is written
MINIFY=os.environ.get("QISSA_MINIFY")=="1"
MINJS=os.path.join(os.path.dirname(os.path.abspath(__file__)),"minify_app.js")
if MINIFY:
    if not shutil.which("node"): sys.exit("pubsplit: QISSA_MINIFY=1 needs node (and terser 5: see tools/minify_app.js), or QISSA_MINIFY=0")
    if subprocess.run(["node",MINJS,"--check"],stdout=subprocess.DEVNULL).returncode!=0: sys.exit("pubsplit: QISSA_MINIFY=1 but terser is not available — nothing written")
# (v374-WEB) QISSA_CODESPLIT=1 (tools/build_site.sh sets it; off here, so the smoke suite, inventory.py and the APK keep the whole code) cuts
# the CODE in two as well: tools/split_code.js writes the core (what the door and a story's reading run: tools/code_split.json, measured by
# tools/split_measure.js) and three late files the core fetches after the first story. It also takes out of the core slice what the door does
# not read (below: DATA_LATE, the notes' examples and sources, the stories' new-word lists). It needs node and terser's acorn, as the minify.
CODESPLIT=os.environ.get("QISSA_CODESPLIT")=="1"
PACK=os.environ.get("QISSA_PACK")=="1"   # (v375-WEB) see packjs below; needs node
SPLITJS=os.path.join(os.path.dirname(os.path.abspath(__file__)),"split_code.js")
if CODESPLIT and (not shutil.which("node") or subprocess.run(["node",MINJS,"--check"],stdout=subprocess.DEVNULL).returncode!=0): sys.exit("pubsplit: QISSA_CODESPLIT=1 needs node and terser (tools/minify_app.js) — nothing written")
# (v380-SIZE) git stores the page without its data: when the source is this repository's own page and it is not the one content/page_data.lock.json
# names (a fresh checkout, another branch's page), it is built first. A lone copy of this file (the suite's speed A/B base) has no page_data.py beside it.
APP380=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if os.path.realpath(src)==os.path.realpath(os.path.join(APP380,"prototype","reader.html")):
    sys.path.insert(0,os.path.join(APP380,"tools"))
    try: import page_data
    except ImportError: page_data=None
    if page_data: page_data.ensure()
# >>> v377-SUI — QISSA_SPLIT_CACHE=<dir> (only the smoke suite sets it): the same reader split by the same tool under the same options is
# split ONCE and then handed out. The key is the CONTENT (reader, this file, every QISSA_* option), never a date. The first caller splits and
# stores; one that comes meanwhile waits for it. A copy's data/ files are hard links (they are read, never edited), everything else is a real
# copy. A stored file whose size or time moved — somebody wrote through a link — is never handed out: the reader is split again. Not for the
# minified, code-split or packed forms (they depend on node's tools as well). Unset, this block does nothing.
CACHE377=os.environ.get("QISSA_SPLIT_CACHE") if not (MINIFY or CODESPLIT or PACK) else None
if CACHE377:
    import hashlib,fcntl
    _h=hashlib.sha256(json.dumps([os.path.basename(src),sorted((k,v) for k,v in os.environ.items() if k.startswith("QISSA_") and k!="QISSA_SPLIT_CACHE")]).encode())
    for _f in (__file__,src): _h.update(hashlib.sha256(open(_f,"rb").read()).digest())
    C377=os.path.join(CACHE377,_h.hexdigest()[:20]); os.makedirs(CACHE377,exist_ok=True)
    _lk=open(C377+".lock","w"); fcntl.flock(_lk,fcntl.LOCK_EX)   # held until this process ends, however it ends
    def _sig(d): return [[os.path.relpath(os.path.join(r,f),d),os.stat(os.path.join(r,f)).st_size,os.stat(os.path.join(r,f)).st_mtime_ns] for r,_,fs in sorted(os.walk(d)) for f in sorted(fs)]
    def _hand(a,b):
        for n,_,_ in _sig(a):
            to=os.path.join(b,n); os.makedirs(os.path.dirname(to),exist_ok=True)
            if os.path.lexists(to): os.remove(to)
            if n.startswith("data"+os.sep):
                try: os.link(os.path.join(a,n),to); continue
                except OSError: pass
            shutil.copyfile(os.path.join(a,n),to)
    try: _m=json.load(open(C377+".json",encoding="utf-8"))
    except (OSError,ValueError): _m=None
    if _m and _m["sig"]==_sig(os.path.join(C377,"out")):
        _hand(os.path.join(C377,"out"),out); sys.stdout.write(_m["say"]); sys.exit(0)
# <<< v377-SUI
os.makedirs(os.path.join(out,"data"),exist_ok=True)
t=open(src,encoding="utf-8").read()
# (v375-WEB) QISSA_VOICE377 (tools/build_site.sh): the stories whose recorded voice this site really carries, as tools/voice_gate.py allowed them; "" = none.
# Not set (the suite, the APK): the page keeps the list it was built with.
if os.environ.get("QISSA_VOICE377") is not None:
    t=re.sub(r'(?m)^const VOICE377 = \[[^\]]*\];',lambda m:"const VOICE377 = "+json.dumps([x for x in os.environ["QISSA_VOICE377"].split(",") if x],separators=(",",":"))+";",t,count=1)
i=t.find("// __DATA_START__"); j=t.find("// __DATA_END__")
assert i>0 and j>i, "data markers missing"
seg=t[i:j]
if "\nconst GRAMMAR" not in seg: sys.exit(f"pubsplit: {src} is the page as git stores it, without its data — run python3 tools/build_prototype.py and split the page it builds; nothing written")
os.makedirs(os.path.join(out,"data"),exist_ok=True)
s=seg.find("const STORIES = "); g=seg.find("\nconst GRAMMAR")
lit=seg[s+len("const STORIES = "):g].rstrip().rstrip(";")
if lit.startswith("JSON.parse("): arr=json.loads(json.loads(lit[len("JSON.parse("):-1]))
else: arr=json.loads(lit)
rest=seg[g+1:]; head=seg[:s]
d=lambda o: json.dumps(o,ensure_ascii=False,separators=(",",":"))
def jp(o):   # an object literal: Chromium parses it faster than JSON.parse("…") of the same data (wave 127 measurement)
    return d(o).replace("</","<\\/")
# (v341-S) THE DOOR BEFORE THE BODIES. d1 (the core) carries every story's catalog fields and the tables after them, and calls the
# shell; the bodies (chapters, morph, glossary) ride in slices of about BODY_LIM bytes, a few stories each, named by a hash of
# their content (data/b<k>-<hash>.js), so a new build re-downloads only the slices whose stories changed. The page's loader
# inserts the core after one frame; the shell (BODY341) fetches the bodies after the door, the tapped story's slice first.
import hashlib
BODY_KEYS=("chapters","morph","glossary","course351","about"); BODY_LIM=int(os.environ.get("QISSA_BODY_LIM","2500000"))   # (v351-I) course351: the Iẓhār course rides in its story's body
# (v354-S) about: a story's provenance text (0.9 MB raw / ~0.2 MB gzip of the core for 102 stories) is read only by openAbout, which waits
# for that story's body (bodyGate341) — it rides in the body slice; BODY341.KEYS lists it, so its stub traps a door read (__bodyMiss341)
def hname(prefix,text): return f"data/{prefix}-{hashlib.sha256(text.encode()).hexdigest()[:10]}.js"
meta=[{k:v for k,v in p.items() if k not in BODY_KEYS} for p in arr]
# (v374-WEB) a story's new-word list (100 KB of the core's gzip) is only counted at the door: the count stays, the list rides in the grammar slice
lexnew={}
if CODESPLIT:
    for m in meta:
        if isinstance(m.get("lexNew"),list): lexnew[m["id"]]=m["lexNew"]
    meta=[{k:(len(v) if k=="lexNew" and isinstance(v,list) else v) for k,v in m.items()} for m in meta]
bodies=[]; cur=[]; curb=0
for p in arr:
    b={k:p[k] for k in BODY_KEYS if k in p}; n=len(d(b).encode())
    if cur and curb+n>BODY_LIM: bodies.append(cur); cur=[]; curb=0
    cur.append((p["id"],b)); curb+=n
if cur: bodies.append(cur)
# (v354-S) two tables no door reads ride in the LAST body slice, declared before its arrival call: ALFIYYA_JSON (130 KB, read only by a
# grammar note's Elfiye card and its round — openRef waits for every body) and AMTHAL (the proverbs' index, 0.3 MB, which no screen reads).
# `var`, so a re-run slice cannot throw; Alfiyya352.data tests `typeof` and caches nothing before BODY341.ready() — 0.4 MB raw / 67 KB gzip
# off the core; QISSA_NO_LATE354=1 keeps them in the core
late=""
if os.environ.get("QISSA_NO_LATE354") != "1":
    # (v491-UST) USTAD491 / VOTES491 (the small teacher's sentences, the engine's vote per word): read only by Ustad491 / Olgu491
    # (v494-CUM) SLIP494 (the word lists of «Cümleme bak»): read only by Slip494, whose button waits for every body
    # (v492-FIL) MANA492 (the verb-meaning engine's irregular forms): read only by Mana492, silent without it
    # (v365-M) IBARI365 / SILA365 (the set expressions, the verb with its preposition): read only by Ibari365 / Sila365 on first need
    # (v495-HIZ) TUR495 (the ready questions of seven games): read only by Tur495, whose games wait for every body. INSAF (al-Inṣāf's questions, 34 KB gzip of the core slice) in the PLAIN
    # split only: the hosted split already sends it late (DATA_LATE, with a trap that g1 takes down). Its readers (InsafData.data) ask typeof and keep nothing
    # (v491-FST) VERSE379 (which sentences hold a verse: no game may put another ending on them), FIRST379 and LIKE379 (the first steps' cards at the head
    # of the games) stay in the core: 25 KB gzip, and the games open before the tables are in
    for nm in ("ALFIYYA_JSON","AMTHAL","ALFCOURSE358","ALFTEXT371","IZTEXT371","IBARI365","SILA365","MASALA378","JANA365","HURUF371","QATR368","TASHKIL369","TASHKIL369_T","TASHKIL369_F","TASHKIL369_E","SHAHID378_T","USTAD491","VOTES491","HERE491","PLAIN491","MANA492","SLIP494","TUR495")+(() if CODESPLIT else ("INSAF",)):   # (v371-X) + ALFTEXT371, the Alfiyya course's explanations (read only by AlfText371)   # (v371-S) + HURUF371, the particles course (read only by Huruf371)   # (v369-vowel) + the trained vowelling prior's four strings (read only by Tashkil369 on the first typed sentence)   # (v368-Q) + QATR368, Sharḥ Qaṭr al-Nadā's map (read only by Qatr368)   # (v365-N) + JANA365, al-Janā al-dānī's map (read only by Jana365)   # (v358-A) ALFCOURSE358: the Alfiyya course (~0.8 MB raw / ~0.2 MB gz), read only by Alfiyya358
        k=rest.find("\nconst "+nm+" = ")
        if k<0: continue
        e=rest.find("\n",k+1); line=rest[k+1:e if e>=0 else len(rest)]
        if not line.endswith(";"): continue
        late+="var"+line[len("const"):]+"\n"; rest=rest[:k]+rest[k+1+len(line):]
# (v375-WEB) QISSA_PACK=1 (tools/build_site.sh): the bodies, the grammar slice and the late tables as gzip'd columns (tools/pack_bodies.js; Pack375 in
# the reader unpacks them) — the .js forms below stay what the suite, inventory.py and the APK build use
def packjs(cmd,obj,*a):
    with tempfile.TemporaryDirectory() as td:
        f=os.path.join(td,"in.json"); open(f,"w",encoding="utf-8").write(json.dumps(obj,ensure_ascii=False))
        r=subprocess.run(["node",os.path.join(os.path.dirname(os.path.abspath(__file__)),"pack_bodies.js"),cmd,f,out,*a],stdout=subprocess.PIPE)
        if r.returncode!=0: sys.exit("pubsplit: the packs failed (QISSA_PACK=1)")
        return json.loads(r.stdout)
def tablist(text): return [[m[1],json.loads(m[2])] for m in re.finditer(r"^(?:const|var) (\w+) = (.*);$",text,re.M)]   # NAME = JSON;
packs=None; tabs=None
# (v495-HIZ) THE SMALL TABLES FIRST. A word's card, the engines and a lesson read 19 small tables (0.28 MB) that rode at the head of the grammar slice and among the labs' tables, 2.7 MB in
# front of them. With QISSA_PACK they are a file of their own, data/g0, asked for right after the late code (BODY341.pump); late495: the names left for v1, which the page
# watches until they are in (Part493.trip). Without QISSA_PACK nothing changes.
SMALL495=("HERE491","IBARI365","MANA492","SILA365","USTAD491","VOTES491","PLAIN491","SLIP494","MASALA378")
small495=[]; late495=[]; small=None
if PACK:
    packs=packjs("build",{i:b for c in bodies for i,b in c})
    ts=tablist(late) if late else []
    if CODESPLIT: small495=[x for x in ts if x[0] in SMALL495]; ts=[x for x in ts if x[0] not in SMALL495]; late495=[x[0] for x in ts]
    if ts: tabs=packjs("vars",ts,"v1")["name"]
body_list=packs["packs"] if PACK else []
for k,chunk in enumerate([] if PACK else bodies):
    text=(late if k==len(bodies)-1 else "")+"__qissaBodies341("+jp({i:b for i,b in chunk})+");\n"
    fn=hname(f"b{k+1}",text); open(os.path.join(out,fn),"w",encoding="utf-8").write(text)
    body_list.append([fn,[i for i,_ in chunk]])
# (v350-S) THE GRAMMAR TABLES' BODIES AFTER THE DOOR. GRAMMAR was 1.0 MB of the core's 1.6 MB gzip and CATECHISM 0.17 MB; the door reads
# of them only ids, titles, groups, levels, the rule of the day's book lines (an example that cites a book, and a note's first own example)
# and a question's id. The core keeps exactly that ("light"); the rest (a note's explanation, question, mistakes, plain text and its whole
# examples list; a question's text, answer, Arabic and notes) rides in data/g1-<hash>.js, which the shell (BODY341) fetches FIRST after
# the door and merges into the same objects in their original key order. Until it is in, BODY341.ready() is false, so every door that
# reads the corpus (search, games, Atölye, deck, progress, a word's sheet, a grammar note, a story) waits exactly as for a story body.
# A smoke check proves the door reads no missing field and that the merged tables equal the repository reader's.
G_HEAVY=("explanation","question","mistakes","plain","statement","emsile359")+((("sources","related","amil","amilTr")+(() if PACK else ("mamul",))) if CODESPLIT else ())   # (v359-E) the Amthila tables ride in the grammar slice; (v495-HIZ) with g0 a card's reason comes before that slice and names a role's family (mamul, one word a note): it stays in the core
C_KEEP=("n","id","story","chapter","verified","src","kind")
# (v374-WEB) tables only the engines read (late code): they ride before the grammar slice's arrival call. A read before that is written down (__lateMiss374).
DATA_LATE=("IRAB_MODEL","INSAF","ILAL","ISTILAH372","USUL","BAB_MODEL","MUJAM490","FIGURE_MODEL","ISHTIQAQ_LAW","LESSONS491")
# (v374-WEB) the door asks one thing of the notes' examples: does the note carry a line of one of the four books, and how many (RuleDay344.lines —
# BOOKS and bookLine, repeated here; tools/web_launch_test.js compares the day's rule before and after the slice). Such an example keeps its cite.
import re
RD_BOOKS=re.compile(r"(^|/)(shudhur-al-dhahab-qawaid\.jsonl|tasrif-al-izzi-src\.txt|marah-al-arwah-src\.txt|qawaid-al-irab-ibn-hisham-matn\.txt):")
def rd_line(x): return isinstance(x,dict) and bool(x.get("cite")) and " · " not in x["cite"] and "…" not in str(x.get("ar")) and bool(RD_BOOKS.search(x["cite"]))
gsplit=None
def _cut(text, name):
    k=text.find("const "+name+" = ")
    if k<0: return None
    e=text.find("\n",k); line=text[k:e if e>=0 else len(text)]
    if not line.endswith(";"): return None
    return k, k+len(line), json.loads(line[len("const "+name+" = "):-1])
cg=_cut(rest,"GRAMMAR"); cc=_cut(rest,"CATECHISM")
if cg and cc and os.environ.get("QISSA_NO_GSPLIT") != "1":
    G=cg[2]; C=cc[2]; gl={}; gh={}
    for gid,g in G.items():
        l={}; h={}
        for k,v in g.items():
            if k in G_HEAVY: h[k]=v
            elif k=="examples" and isinstance(v,list) and CODESPLIT:
                l[k]=[{"cite":x["cite"],"ar":""} for x in v if rd_line(x)]
                if v: h[k]=v
            elif k=="examples" and isinstance(v,list):
                own=[False]; keep=[x for x in v if (isinstance(x,dict) and x.get("cite")) or (not own[0] and not own.__setitem__(0,True))]
                l[k]=keep
                if len(keep)<len(v): h[k]=v
            else: l[k]=v
        gl[gid]=l
        if h: h["__o"]=list(g.keys()); gh[gid]=h
    cl=[]; ch=[]
    for bi,b in enumerate(C):
        b2={k:v for k,v in b.items() if k!="items"}; its=[]
        for ii,it in enumerate(b.get("items") or []):
            l={k:v for k,v in it.items() if k in C_KEEP}; h={k:v for k,v in it.items() if k not in C_KEEP}
            its.append(l)
            if h: h["__o"]=list(it.keys()); ch.append([bi,ii,h])
        if "items" in b: b2["items"]=its
        if list(b2.keys())!=list(b.keys()): b2={k:b2[k] for k in b.keys()}
        cl.append(b2)
    parts=sorted([(cg[0],cg[1],"const GRAMMAR = "+jp(gl)+";"),(cc[0],cc[1],"const CATECHISM = "+jp(cl)+";")],reverse=True)
    for a,z,s in parts: rest=rest[:a]+s+rest[z:]
    glate=""
    if CODESPLIT:
        for nm in DATA_LATE:
            k=rest.find("const "+nm+" = ")
            if k<0 or (k and rest[k-1]!="\n"): continue
            e=rest.find("\n",k); line=rest[k:e if e>=0 else len(rest)]
            if not line.endswith(";"): continue
            glate+=line+"\n"; rest=rest[:k]+rest[k+len(line):]
    gtabs=tablist(glate)
    if glate: glate+="for (const k of "+json.dumps(DATA_LATE)+") delete window[k];\n"   # their traps go: the tables are in
    gtext=glate+"__qissaGrammar350("+jp(dict({"g":gh,"c":ch},**({"n":lexnew} if CODESPLIT else {})))+");\n"
    if PACK and CODESPLIT: small=packjs("vars",gtabs+small495,"g0")["name"]; gtabs=[]
    if PACK: gsplit=packjs("vars",gtabs+[["=",dict({"g":gh,"c":ch},**({"n":lexnew} if CODESPLIT else {}))]],"g1")["name"]
    else: gsplit=hname("g1",gtext); open(os.path.join(out,gsplit),"w",encoding="utf-8").write(gtext)
# ==== v492-HIZ BEGIN — the core slice carries nothing twice and nothing the core code does not read (hosted copy only: QISSA_CODESPLIT)
# 1. The page's own CATALOG (inline, for the first cards) names every story already: what a story repeats from it is taken from there when the slice runs, in the
#    key order the repository's page has. Only a field equal in ALL stories is left out; tools/web_launch_test.js compares every story with the repository's page.
# 2. The code is split first, so that this file can look (core_words.json): a table (NAME = JSON;) whose name stands nowhere in the core code rides at the head of the first late file.
#    Nobody has to list it. BODY341.arriveG350 fills CATECHISM from the grammar slice, which is asked for after the late code only: that one use does not count.
# 3. The titles of the notes: the core reads those of the rule of the day (rd_line). A course's page names others, but it waits for the tables (Lab375.course); they ride with the late code.
LATE492=[]; LAST493=[]; split492=None   # (v493-KIT) LAST493: the small book rides at the head of the LAST late file, so that the first lesson does not wait for it
if CODESPLIT:
    pg=t[:i]+"\n</script>"; cs=pg.find("<script>"); code=pg[cs+len("<script>"):pg.find("</script>",cs)]
    a,z=code.find("// __CATALOG_START__"),code.find("// __CATALOG_END__"); assert 0<=a<z,"catalog markers"
    CAT={c["id"]:c for c in json.loads(re.search(r"(?m)^const CATALOG = (.*);$",code[a:z])[1])}
    with tempfile.TemporaryDirectory() as td:
        f=os.path.join(td,"app.js"); open(f,"w",encoding="utf-8").write(code[:a]+code[z+len("// __CATALOG_END__"):])
        if subprocess.run(["node",SPLITJS,f,td]).returncode!=0: sys.exit("pubsplit: the code split failed (QISSA_CODESPLIT=1) — nothing written for the code")
        split492=[open(os.path.join(td,"core.js"),encoding="utf-8").read()]; k=1; seen=set(json.load(open(os.path.join(td,"core_words.json"),encoding="utf-8")))
        while os.path.exists(os.path.join(td,f"late{k}.js")): split492.append(open(os.path.join(td,f"late{k}.js"),encoding="utf-8").read()); k+=1
    same=[k for k in meta[0] if k!="id" and all(m["id"] in CAT and k in m and k in CAT[m["id"]] and d(m[k])==d(CAT[m["id"]][k]) for m in meta)]
    order=list(meta[0]); odd=[m["id"] for m in meta if list(m)!=order]; assert not odd,"a story's fields stand in another order: "+", ".join(odd[:3])
    stories492="const STORIES = ((A, K, C) => A.map(s => { const c = C.get(s.id), o = {}; for (const k of K) o[k] = k in s ? s[k] : c[k]; return o; }))("+jp([{k:v for k,v in m.items() if k not in same} for m in meta])+", "+jp(order)+", new Map(CATALOG.map(c => [c.id, c])));\n"
    keep=[]
    for line in rest.split("\n"):
        m=re.match(r"const (\w+) = (?=[\[{\"]).*;$",line)
        if m and m[1] not in seen: (LAST493 if m[1]=="KITAB493" else LATE492).append(line)
        else: keep.append(line)
    rest="\n".join(keep)
    gt=_cut(rest,"GRAMMAR")
    if gsplit and gt:
        out492={n:g["title"] for n,g in gt[2].items() if "title" in g and not g.get("examples") and n in gh}
        light={n:({k:v for k,v in g.items() if k!="title"} if n in out492 else g) for n,g in gt[2].items()}
        rest=rest[:gt[0]]+"const GRAMMAR = "+jp(light)+";"+rest[gt[1]:]
        LATE492.append("for (const [k, t] of Object.entries("+jp(out492)+")) GRAMMAR[k].title = t;")   # (their place among the keys comes back with the grammar slice: __o)
    core_text="// __DATA_START__\n"+stories492+re.sub(r"\n{2,}","\n",rest)
else: core_text=head+"const STORIES = "+jp(meta)+";\n"+rest
# ==== v492-HIZ END
core=hname("d1",core_text); open(os.path.join(out,core),"w",encoding="utf-8").write(core_text)
ones=[packs["one"][i] for _,ids in body_list for i in ids] if PACK else []
names=[core]+([small] if small else [])+([gsplit] if gsplit else [])+([tabs] if tabs else [])+([packs["base"]] if PACK else [])+[b[0] for b in body_list]
tags="".join(f'<script src="{n}"></script>' for n in [core])
page=t[:i]+"// data served from data/*.js for the hosted copy — the repository reader keeps it inline\n</script>"+tags+"<script>\n"+t[j:]
# (wave 150) the CODE leaves the page too: an external classic script is compiled off the main thread as it streams in, and
# its bytecode is kept in the browser's code cache from the second visit on, while an inline script of 3.9 MB is re-parsed
# on every launch. Measured at 4× CPU through route interception: boot 2.5–3.3 s → 1.8 s, the longest task 847 → 210 ms.
# The page keeps the CATALOG and the skeleton inline; app.js is the first script of the body; the data scripts are inserted
# by a loader after ONE FRAME, in order (async=false keeps insertion order), so the skeleton shelf is on screen before the
# first data file parses — on every host, file:// included.
cs=page.find("<script>"); ce=page.find("</script>", cs)
code=page[cs+len("<script>"):ce]
cat_i=code.find("// __CATALOG_START__"); cat_j=code.find("// __CATALOG_END__")
assert cat_i>=0 and cat_j>cat_i, "catalog markers"
catalog=code[cat_i:cat_j+len("// __CATALOG_END__")]
app=code[:cat_i]+code[cat_j+len("// __CATALOG_END__"):]
# (v372-OPS) the code is named by its content hash (app-<10 hex>.js), as the data slices are: one name, one content. With a fixed
# «app.js» the worker refreshed the page and the code separately, so a launch that refreshed the 0.4-MB page but not the 6-MB code
# before it closed started the next one with the new page and the OLD code (v371-T round 4). A page now names exactly the code it
# was built with; a host may cache it for a year (immutable). QISSA_APP_PLAIN=1 writes the old fixed name.
# (v372-SEC) QISSA_MINIFY=1: the code is minified by terser (tools/minify_app.js) BEFORE its hash is taken, so the name still names
# exactly this content. Off by default here (the smoke suite, inventory.py and the APK build split the readable code); on by default in
# tools/build_site.sh (the Pages site, the own-host bundle). A missing terser or node is a failed build, never a silent readable ship.
# (v374-WEB) the late files take the code's own name shape (app-<hash>.js): the worker keeps, prunes and updates them as it does the code.
import tempfile
def minify(text):
    if not MINIFY: return text
    with tempfile.TemporaryDirectory() as td:
        a_in,a_out=os.path.join(td,"app.js"),os.path.join(td,"app.min.js")
        open(a_in,"w",encoding="utf-8").write(text)
        r=subprocess.run(["node",MINJS,a_in,a_out])
        if r.returncode!=0 or not os.path.exists(a_out): sys.exit("pubsplit: the minify failed (QISSA_MINIFY=1) — nothing written for the code")
        return open(a_out,encoding="utf-8").read()
def appfile(text):
    n="app.js" if os.environ.get("QISSA_APP_PLAIN")=="1" and not CODESPLIT else "app-"+hashlib.sha256(text.encode()).hexdigest()[:10]+".js"
    open(os.path.join(out,n),"w",encoding="utf-8").write(text); return n
late_names=[]
if CODESPLIT:
    app=split492[0]   # (v492-HIZ) split above, before the core slice was written
    for k,x in enumerate(split492[1:]): y=minify(x); c=y.find("*/")+2 if y.startswith("/*!") else 0; late_names.append(appfile(y[:c]+("\n"+"\n".join(LATE492)+"\n" if not k and LATE492 else "")+("\n"+"\n".join(LAST493)+"\n" if k==len(split492)-2 and LAST493 else "")+y[c:]))   # (the rights line stays the first)
appname=appfile(minify(app))
data_names=list(names)
assert small or not small495,"the small tables have no file"   # (v495-HIZ) (no grammar slice: QISSA_NO_GSPLIT)
# (v492-HIZ) what each file weighs on the line, in KB: the waiting pill counts these (Late374.sum492); raw: the code files' bytes as the browser reads them
import gzip as gz492
def kb492(n): b=open(os.path.join(out,n),"rb").read(); return max(1,round((len(b) if n.endswith(".bin") else len(gz492.compress(b,6)))/1024))
sizes492={"code":[kb492(n) for n in late_names],"raw":[os.path.getsize(os.path.join(out,n)) for n in late_names],"s":kb492(small) if small else 0,"g":kb492(gsplit) if gsplit else 0,"t":kb492(tabs) if tabs else 0,"b":[kb492(b[0]) for b in body_list]} if late_names else None
loader=("<script>(function(){var L="+json.dumps([core])+";window.__qissaSlices341={core:L,"+("grammar:"+json.dumps(gsplit)+"," if gsplit else "")+("small:"+json.dumps(small)+",late495:"+json.dumps(late495,separators=(",",":"))+"," if small else "")+("code:"+json.dumps(late_names)+",kb492:"+json.dumps(sizes492,separators=(",",":"))+"," if late_names else "")+("tables:"+json.dumps(tabs)+"," if tabs else "")+("base:"+json.dumps(packs["base"])+",one:"+json.dumps(ones,separators=(",",":"))+",mb:"+str(max(1,round(sum(os.path.getsize(os.path.join(out,n)) for n in names[1:])/1e6)))+"," if PACK else "")+"bodies:"+json.dumps(body_list,ensure_ascii=False)+"};"
        +("("+json.dumps(DATA_LATE)+").forEach(function(k){Object.defineProperty(window,k,{configurable:true,get:function(){window.__lateMiss374.push(k)}})});" if late_names else "")+
        ("function go(){L.forEach(function(n){var s=document.createElement('script');s.src=n;s.async=false;document.body.appendChild(s);});}"
        "if(window.requestAnimationFrame)requestAnimationFrame(function(){setTimeout(go,0);});else go();})();</script>" if not PACK else
        # (v375-WEB) a .b. file (stored Brotli) that did not run as code — a header lost or doubled on the way — is asked for by its plain name (Pack375.ran)
        "function add(n,d){var s=document.createElement('script');s.src=n;s.async=false;s.onload=s.onerror=function(e){var p=n.replace('.b.','.');if(p!==n&&!(window.__b375||{})[n])add(p,d);else{if(e.type==='error')lost();if(d)d();}};document.body.appendChild(s);}"
        # (v380-WEB) a build whose files are not on the device: the worker of v487 and before stored a new page ahead of its files, so an app closed in the
        # middle of an update could open without a network as an empty shell. It says so now, in words that are true after a cut-off first visit too, in both languages (the learner's choice is not readable yet
        # without the code), and starts again by itself when the network is back
        "function lost(){if(document.getElementById('lost380'))return;var d=document.createElement('div');d.id='lost380';d.setAttribute('role','alert');d.style.cssText='position:fixed;inset:0;z-index:99999;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;padding:24px;text-align:center;background:#fbf6ec;color:#2b2118;font:17px/1.5 system-ui,sans-serif';"
        "[['en','The app is not fully downloaded yet. Connect to the internet and it will open.'],['tr','Uygulama henüz tam olarak indirilmedi. İnternete bağlanın, uygulama açılacaktır.']].forEach(function(t){var p=document.createElement('p');p.lang=t[0];p.style.margin='0';p.textContent=t[1];d.appendChild(p);});"
        "var b=document.createElement('button');b.type='button';b.textContent='Try again · Yeniden dene';b.style.cssText='min-height:48px;padding:0 22px;border:0;border-radius:12px;background:#2b2118;color:#fbf6ec;font:inherit';b.onclick=function(){location.reload();};d.appendChild(b);document.body.appendChild(d);window.addEventListener('online',function(){location.reload();});}"
        "function go(){L.forEach(function(n){add(n);});}function start(){if(window.requestAnimationFrame)requestAnimationFrame(function(){setTimeout(go,0);});else go();}"
        "var A="+json.dumps(appname)+",P=A.replace('.b.','.');if(P!==A&&!(window.__b375||{})[A])add(P,start);else{if(!window.BODY341)lost();start();}})();</script>"))
page=page[:cs]+"<script>\n"+catalog+"\n</script><script src=\""+appname+"\"></script>"+loader+page[ce+len("</script>"):]
page=page.replace(tags,"<!-- data/*.js are loaded by the loader above: "+" ".join(data_names)+" -->")
# (v373-TWIN) the core slice is fetched beside the code, not after it: the loader inserts it only once app.js has run (a frame later), so on
# a slow link the core's download waited for the code's parse and compile (slow 4G at 4x CPU: the link idle ~2.6 s before the core). A
# preload hint starts it with the page; the loader's script element takes the preloaded response (same URL, a script, no CORS). The same
# bytes, the same order of execution. QISSA_NO_PRELOAD373=1 leaves it out.
if os.environ.get("QISSA_NO_PRELOAD373") != "1" and '<link rel="manifest"' in page:
    page=page.replace('<link rel="manifest"','<link rel="preload" as="script" href="'+core+'">\n<link rel="manifest"',1)
names[0:0]=[appname]+late_names
# v491-DSA BEGIN — the Arabic face (tools/ar_font.py put its two files into the page as data URIs) becomes one content-named file a weight, fonts/<family>-<weight>-<hash>.woff2,
# preloaded: the same bytes, once, kept for ever. Before the comments go: the block stands between two. No other tool is asked, so a copy of this file alone does it too. QISSA_FONT_INLINE=1 (the APK) leaves them in the page.
fonts=[]
if os.environ.get("QISSA_FONT_INLINE")!="1":
    import base64
    def fontfile(m):
        raw=base64.b64decode(m[4]); n="fonts/%s-%s-%s.woff2"%(re.sub(r"[^a-z0-9]+","-",m[2].lower()),m[3],hashlib.sha256(raw).hexdigest()[:10])
        os.makedirs(os.path.join(out,"fonts"),exist_ok=True); open(os.path.join(out,n),"wb").write(raw); fonts.append(n)
        return m[1]+'"'+n+'"'+m[5]
    a=page.find("/*ARFONT491[*/"); z=page.find("/*]ARFONT491*/")
    if 0<=a<z:
        page=page[:a]+re.sub(r'(@font-face\{font-family:"([^"]+)";font-style:normal;font-weight:(\d+);[^{}]*?url\()data:font/woff2;base64,([A-Za-z0-9+/=]+)(\))',fontfile,page[a:z])+page[z:]
        # (v492-HIZ) named, not preloaded: 104 KB of faces ran beside the code the first card needs (1.6 Mbps: that card 0.4 s later). The style sheet asks for them when the first card is laid out; nothing moves when they come (layout shift 0.005 as before)
        page=page.replace('<link rel="manifest"',"".join('<meta name="font492" content="'+n+'">\n' for n in fonts)+'<link rel="manifest"',1)
# v491-DSA END
# (v374-WEB) the hosted page without its stylesheets' comments (the design's notes: a sixth of the page's gzip); the rules are untouched
if CODESPLIT:
    page=re.sub(r"(<style[^>]*>)(.*?)(</style>)",lambda m: m[1]+re.sub(r"[ \t]*/\*(?:[^*]|\*(?!/))*\*/[ \t]*\n?",lambda c: "\n" if c[0].endswith("\n") else " ",m[2])+m[3],page,flags=re.S)
# (v491) … and, in every split copy, without the indentation of their lines and the spaces about a rule's braces (the wave-150 floor: the page stays under 600,000 characters)
page=re.sub(r"(<style[^>]*>)(.*?)(</style>)",lambda m: m[1]+re.sub(r";? \}","}",re.sub(r" \{ ","{",re.sub(r"\n\s+","\n",m[2])))+m[3],page,flags=re.S)
name=os.path.basename(src)
open(os.path.join(out,name),"w",encoding="utf-8").write(page)
names+=fonts   # (v491-DSA)
say="".join(f"{n} {os.path.getsize(os.path.join(out,n))}\n" for n in names)
say+=" ".join(map(str,["page", name, os.path.getsize(os.path.join(out,name)), "body slices", len(body_list), "stories per slice", [len(b[1]) for b in body_list]]))+"\n"
say+="files=" + json.dumps({n:n for n in names})+"\n"
if CACHE377:   # (v377-SUI) stored from what was just written, by content name; the manifest last, so a stopped run leaves no half copy that counts
    shutil.rmtree(C377,ignore_errors=True); o377=os.path.join(C377,"out"); os.makedirs(os.path.join(o377,"data")); os.makedirs(os.path.join(o377,"fonts"))
    for n in names+[name]: shutil.copyfile(os.path.join(out,n),os.path.join(o377,n))
    json.dump({"sig":_sig(o377),"say":say},open(C377+".json","w",encoding="utf-8"))
sys.stdout.write(say)
