# -*- coding: utf-8 -*-
"""edu_colab.py — (v376-LLM) everything the notebook tools/llm/colab/edu_llm.ipynb does, as one script: the notebook's cells only call it, so what
was rehearsed on a CPU here is the same code that runs on the owner's GPU.

  python edu_colab.py quick  --home DIR --base MODEL --name RUN [--hours 2.5] [--cpu]     about 15 minutes: proves the setup, finds a mode that works,
                                                                                         measures the speed and writes DIR/runs/RUN/plan.json
  python edu_colab.py before …    the UNTRAINED model answers the DEV panel (two worked examples in front of each question)
  python edu_colab.py train  …    trains by the plan; run again after a disconnect: it goes on from the last checkpoint in DIR
  python edu_colab.py after  …    the trained model answers the same panel → the verdict in Turkish, before / after, with a few answers to read
  python edu_colab.py pack   …    DIR/out/RUN_return.zip — the one file to send back
The modes, tried in this order until one trains with a finite loss: `fp16` (half precision, no 4-bit library), `fp16-gc` (the same with gradient
checkpointing: less memory, slower), `qlora` (4-bit). --cpu is the rehearsal: full precision, a few steps, a few questions.
"""
import argparse, importlib.util, json, os, pathlib, re, shutil, subprocess, sys, time, zipfile

HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import iarab_train as I
from iarab_train import ckpts, finished, whole  # noqa: E402  (no torch in it until a model is opened)
KIT = "edu2"      # cell 3 of the notebook looks for this line: an older package is refused
MODES = {"fp16": ["--fp16"], "fp16-gc": ["--fp16", "--gc"], "qlora": ["--qlora"], "cpu": []}
STEP = 16      # rows a training step; how many of them at a time (A.bs) is chosen by the memory trial
SAFE = 4.0      # hours for the whole evening, cells 4 to 8. A choice, not a measurement: Colab promises the free GPU for no fixed time
FULL = re.compile("out of (?:GPU )?memory|OutOfMemory", re.I)


def say(*a): print(*a, flush=True)


# the English lines of the training program, said in plain Turkish on the screen (the log keeps them as they are)
TR = [(r"!! time is up: stopped at step (\d+) of (\d+)", r"Süre doldu (adım \1 / \2): model kaydediliyor. Bu normaldir."), (r"!! an unfinished checkpoint is passed over.*", "Yarım kalmış bir kayıt atlandı; bir önceki kayıttan sürüyor. Bu normaldir."),
      (r"!! out of GPU memory.*", "GPU belleği yetmedi."), (r"!! the loss is not a number.*", "Hesap bozuldu (loss bir sayı değil); bu deneme durduruldu."), (r"!! Drive did not take (\S+):.*", r"Drive'a şu an yazılamadı (\1). İş sürüyor; bir sonraki kayıtta yeniden denenecek."),
      (r"saved to Drive: step (\d+) of (\d+)", r"✓ Drive'a kaydedildi (adım \1 / \2)"), (r"resuming from \(the start\)", "Baştan başlıyor."), (r"resuming from .*checkpoint-(\d+)", r"Kaldığı yerden sürüyor: adım \1."), (r"train examples (\d+) \(skipped (\d+).*", r"Eğitim satırı: \1 (çok uzun olduğu için atlanan: \2)"),
      (r"trainable params: ([\d,]+).*", r"Eğitilen sayı: \1"), (r"adapter → .*", "Eğitilen parça yazıldı."), (r"generate: (\d+) rows \((\d+) already.*", r"Yazılacak cevap: \1 (önceden yazılmış: \2)"), (r"generate seconds: ([\d.]+) · loading: ([\d.]+)", r"Cevaplar \1 saniyede yazıldı; model \2 saniyede açıldı."),
      (r"base model revision: (.*)", r"Modelin sürümü: \1"), (r"most GPU memory used: ([\d.]+) GB of ([\d.]+) GB", r"Kullanılan en çok GPU belleği: \1 / \2 GB")]
TR = [(re.compile(a), b) for a, b in TR]


def tr(l):
    for a, b in TR:
        m = a.search(l)      # a progress bar may stand before it on the same line: only the message is shown
        if m: return m.expand(b)
    return l.rstrip()


def put(a, b, tries=1): return I.put(a, b, tries, lambda l, **k: print("   ", tr(l), flush=True))


def run(cmd, log=None, also=()):
    """a child process: its lines are shown as they come and kept; → (exit code, text). The log is written on the machine and copied to Drive (`log`) from time to time: a Drive that does not answer cannot stop the work"""
    p = subprocess.Popen([sys.executable] + [str(c) for c in cmd], cwd=str(HERE), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace"); L = []; t = time.time()
    here = LOC / pathlib.Path(log).name if log else None; keep = open(here, "w", encoding="utf-8") if log else None      # line by line: a killed step leaves its log
    for l in p.stdout:
        L.append(l); m = re.search(r"speed: (\{.*\})", l)
        if keep: keep.write(l); keep.flush()
        if m:
            d = json.loads(m.group(1))
            if "loss" in d: print("    adım %d / %d · loss %.3f · saniyede %d token · kalan %.1f saat" % (d["step"], d["of"], d["loss"], d["tokens_per_s"], d["hours_left"]), flush=True)
        elif re.search(r"resuming|base model revision|examples|trainable|adapter →|generate:|generate seconds|saved to|  \d+ / \d+|!!|Error|error:|GPU memory|  bellek:", l): print("   ", tr(l)[:200], flush=True)
        if log and (time.time() - t > 120 or "saved to Drive" in l): t = time.time(); [put(a, b) for a, b in [(here, log), *also] if pathlib.Path(a).exists()]
    p.wait()
    if keep: keep.close(); [put(a, b, 2) for a, b in [(here, log), *also] if pathlib.Path(a).exists()]
    return p.returncode, "".join(L)


def why(rc, txt):
    """what a failed step says of itself; a process that was killed says nothing, so it is said here"""
    e = re.findall(r"!!.*|\w*Error.*", txt)
    if e: return tr(e[-1])[:200]
    if rc in (-9, 137): return "program mesaj vermeden KAPATILDI (kod %s): bilgisayarın belleği (RAM) dolmuş ya da Colab onu durdurmuş" % rc
    return "program mesaj vermeden kapandı (kod %s)" % rc


def need_gpu(A):
    """without a GPU the work would go on for hours on the processor and be written down as finished: so it stops here, before anything is touched"""
    if A.cpu: return
    if not all(importlib.util.find_spec(m) for m in ("torch", "transformers", "peft", "accelerate")): sys.exit("OLMADI — programlar kurulu değil. Hiçbir şey bozulmadı.\nNe yapmalı: 1, 2 ve 3 numaralı hücreleri çalıştırın, sonra bu hücreyi yeniden çalıştırın.")
    if subprocess.run([sys.executable, "-c", "import torch, sys; sys.exit(0 if torch.cuda.is_available() else 3)"], capture_output=True).returncode:
        sys.exit("OLMADI — GPU yok. Hiçbir şey bozulmadı; kayıtlarınız duruyor.\nNe yapmalı: Çalışma zamanı → Çalışma zamanı türünü değiştir → T4 GPU → Kaydet; sonra hücreleri 1'den başlayarak çalıştırın.\nColab GPU vermiyorsa bugün bırakın, yarın yeniden deneyin; iş kaldığı yerden sürer. «GPU olmadan bağlan» önerisini eğitim için kabul etmeyin.")


def pull(R, name):
    """an answers file: the longer of the two copies (machine, Drive) is the one that counts → the machine's path"""
    a, b = LOC / name, R / name; n = lambda p: p.stat().st_size if p.exists() else -1
    try:
        if n(b) > n(a): shutil.copyfile(b, a)
    except OSError: pass
    if a.exists():      # a line cut off by a disconnect is taken out: the answer is written again
        L = []
        for l in open(a, encoding="utf-8", errors="replace"):
            try: json.loads(l); L.append(l if l.endswith("\n") else l + "\n")
            except ValueError: pass
        a.write_text("".join(L), encoding="utf-8")
    return a


def paths(A):
    global LOC; LOC = HERE / "yerel" / A.name; LOC.mkdir(parents=True, exist_ok=True)      # on the machine; R: on Drive
    R = pathlib.Path(A.home) / "runs" / A.name; R.mkdir(parents=True, exist_ok=True); (pathlib.Path(A.home) / "out").mkdir(exist_ok=True); return R


def train_cmd(A, mode, out, rows, steps=0, save=200, log=10):
    c = ["iarab_train.py", "train", "--data", "data", "--train-file", "data/edu_train.jsonl", "--base", A.base, *(["--revision", A.revision] if A.revision else []), "--out", out, "--train-rows", rows, "--bs", A.bs, "--accum", 2 if A.cpu else STEP // A.bs, "--max-len", 256 if A.cpu else 640, "--save-every", save, "--log-every", log, "--warmup", 5 if steps else 30]
    return c + (["--max-steps", steps] if steps else ["--max-hours", round(A.hours * 1.15, 2)]) + MODES[mode] + (["--threads", A.threads] if A.threads else [])


def gen_cmd(A, mode, out, rows, adapter=None, limit=0, shots=0):
    c = ["iarab_train.py", "generate", "--data", "data", "--base", A.base, *(["--revision", A.revision] if A.revision else []), "--rows", rows, "--out", out, "--bs", A.gen_bs, "--max-new", A.max_new] + [m for m in MODES[mode] if m != "--gc"]
    return c + (["--run", adapter] if adapter else []) + (["--limit", limit] if limit else []) + (["--shots", shots, "--shots-from", "data/edu_train.jsonl"] if shots else []) + (["--threads", A.threads] if A.threads else [])


def panel(A):
    """the DEV panel (in the rehearsal: a few rows of every task)"""
    P = [json.loads(l) for l in open(HERE / "data/edu_panel.jsonl", encoding="utf-8")]; f = HERE / "data" / ("panel_%s.jsonl" % (A.limit or "all"))
    if A.limit: P = [r for t in dict.fromkeys(r["task"] for r in P) for r in [x for x in P if x["task"] == t][:max(1, A.limit // 5)]]
    f.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in P), encoding="utf-8"); return f, P


def quick(A):
    need_gpu(A); R = paths(A); pf = R / "plan.json"; old = {}
    try: old = json.loads((R / "measured.json").read_text())
    except (OSError, ValueError): pass
    if all(old.get(k) for k in ("bs", "gen_bs", "gen_seconds_per_answer")):      # measured before by THIS package: only the plan is made again, with today's SAAT — unless training has begun
        C = [c for c in ckpts(R) + ckpts(LOC) if whole(c, False)]
        if pf.exists() and (C or finished(R)): say("HAZIR — eğitim daha önce %s; kaydı duruyor.%s SAAT değişikliği artık etki etmez.\n5, 6, 7 ve 8 numaralı hücrelere arka arkaya basın; bitmiş işler atlanır." % (("bitmişti", "") if finished(R) else ("başlamıştı", " Son kayıt: adım %d. Oradan sürecek." % max(int(c.rsplit("-", 1)[1]) for c in C)))); return
        say("Hızlı deneme daha önce yapılmış; plan bugünkü SAAT ile yeniden yazılıyor."); make_plan(A, R, old, 0); return
    t0 = time.time(); n1, n2 = (3, 5) if A.cpu else (40, 50); found = None; ways = ["cpu"] if A.cpu else ["fp16", "fp16-gc", "qlora"]; T = {}
    say("\n0/4 · Bellek denemesi: verideki EN BÜYÜK parçalarla bir adım eğitim ve cevap yazma (modelin indirilmesi birkaç dakika sürebilir)"); f, P = panel(A)
    for flag in ([] if A.cpu else ["--fp16"]), ["--qlora"]:
        rc, txt = run(["iarab_train.py", "memory", "--data", "data", "--train-file", "data/edu_train.jsonl", "--rows", f, "--base", A.base, *(["--revision", A.revision] if A.revision else []), "--max-len", 256 if A.cpu else 640, "--max-new", A.max_new] + flag + (["--small"] if A.cpu else []) + (["--threads", A.threads] if A.threads else []), R / ("memory%s.log" % (flag or ["--cpu"])[0].replace("--", "_"))); m = re.search(r"^memory: (\{.*\})", txt, re.M); T = json.loads(m.group(1)) if m else {}
        if "bs" in T: ways = ways if A.cpu else ways[2:] if "--qlora" in flag else ways[1 if T["gc"] else 0:]; break
        say("   " + ("bu yol sığmadı" if m else "bellek denemesi olmadı: " + why(rc, txt)))
        if A.cpu: break
    A.bs, A.gen_bs = T.get("bs", 1 if A.cpu else 2), T.get("gen_bs", 2 if A.cpu else 4); say("   → eğitimde %d satır, sınavda %d soru birden%s" % (A.bs, A.gen_bs, "" if T else " (ölçülemedi; en küçük seçildi)"))
    for mode in ways:
        tmp = HERE / ("quick_" + mode); shutil.rmtree(tmp, ignore_errors=True); say("\n1/4 · Deneme eğitimi, yol: %s (%d adım)" % (mode, n1))
        rc, txt = run(train_cmd(A, mode, tmp, 1200, n1, n1, 1 if A.cpu else 10), R / ("quick_%s.log" % mode))
        if rc == 0 and finished(tmp): found = mode; break
        say("   bu yol olmadı: " + why(rc, txt)); say("   → sıradaki yol deneniyor" if mode not in ("cpu", "qlora") else "   → denenecek başka yol yok")
    txt0 = txt
    if not found: sys.exit("OLMADI — hiçbir yol çalışmadı. Son sebep: %s.\nNe yapmalı: Çalışma zamanı → «Oturumu yeniden başlat» (eski adı: «Çalışma zamanını yeniden başlat»), sonra hücreleri baştan bir kez daha çalıştırın. Yine olmazsa bu klasördeki quick_*.log dosyalarını geri gönderin: %s" % (why(rc, txt), R))
    sp = [json.loads(l) for l in open(tmp / "speed.jsonl")]; tps = sp[-1]["tokens_per_s"]; per = sp[-1]["s_per_step"]; m = re.search(r"train examples (\d+).*?([\d.]+) M tokens", txt); mean = float(m.group(2)) * 1e6 / int(m.group(1))
    say("\n2/4 · Yarıda kalma denemesi: aynı eğitim kapandığı yerden sürüyor mu?")
    rc, txt = run(train_cmd(A, found, tmp, 1200, n2, n1, 1 if A.cpu else 5), R / "quick_resume.log")
    if rc or "resuming from" not in txt or "checkpoint-%d" % n1 not in txt: sys.exit("OLMADI — kaldığı yerden sürdüremedi (%s). Geri gönderin: %s" % (why(rc, txt) if rc else "kayıt bulunamadı", R / "quick_resume.log"))
    say("   evet, sürüyor."); say("\n3/4 · Cevap yazma denemesi"); g = tmp / "try.jsonl"; k = 4 if A.cpu else 32; f3 = HERE / "data/panel_try.jsonl"      # rows from the whole panel, so from all five tasks in their own share
    f3.write_text("".join(json.dumps(P[j * len(P) // k], ensure_ascii=False) + "\n" for j in range(k)), encoding="utf-8"); rc, txt = run(gen_cmd(A, found, g, f3, tmp), R / "quick_generate.log")
    if rc: sys.exit("OLMADI — cevap yazamadı (%s). Geri gönderin: %s" % (why(rc, txt), R / "quick_generate.log"))
    secs, load = map(float, re.search(r"generate seconds: ([\d.]+) · loading: ([\d.]+)", txt).groups()); say("\n4/4 · Sınav kâğıdını okuma denemesi")
    rc, txt = run(["edu_eval.py", "score", "--panel", f3, "--pred", g, "--out", tmp / "try.json"], R / "quick_score.log")
    if rc: sys.exit("OLMADI — puanlama çalışmadı. Geri gönderin: %s" % (R / "quick_score.log"))
    tps2 = [json.loads(l) for l in open(tmp / "speed.jsonl")][-1]["tokens_per_s"]; mem = re.search(r"most GPU memory used: ([\d.]+) GB of ([\d.]+) GB", txt0); big = max(T.get("train_gb") or 0, T.get("gen_gb") or 0)
    M = {"mode": found, "bs": A.bs, "gen_bs": A.gen_bs, "memory_trial": T, "tokens_per_s": tps, "tokens_per_s_resumed": tps2, "s_per_step": per, "mean_tokens": round(mean), "gen_seconds_per_answer": round(secs / k, 3), "load_seconds": round(load, 1), "exam_hours": secs / k * len(P) / 3600, "load_hours": load / 3600, "gpu_peak_gb": max(big, float(mem.group(1))) if mem else None, "gpu_total_gb": float(mem.group(2)) if mem else None,
         "base": A.base, "revision_asked": A.revision, "revision_used": (re.findall(r"base model revision: (\w{40})", txt0) or [None])[-1], "quick_minutes": round((time.time() - t0) / 60, 1)}
    (R / "measured.json").write_text(json.dumps(M, indent=1)); shutil.rmtree(tmp, ignore_errors=True); make_plan(A, R, M, (time.time() - t0) / 3600)


def make_plan(A, R, M, spent):
    """how many rows fit into SAAT, when it will end, and whether that is safe → plan.json, or a refusal"""
    total = sum(1 for _ in open(HERE / "data/edu_train.jsonl", encoding="utf-8")); tps, mean, exam = M["tokens_per_s"], M["mean_tokens"], M["exam_hours"]; pf = R / "plan.json"; pf.unlink(missing_ok=True)
    rows = 24 if A.cpu else min(total, int(tps * A.hours * 3600 * .92 / mean)); hours = rows * mean / max(tps, 1) / 3600; load = M["load_hours"]; end6 = exam * 1.5 + hours + 2 * load + .05; total_h = spent + end6 + exam + load + .05      # × 1.5: the first exam has two worked examples in front of each question; the model is opened once for each cell
    plan = {**M, "rows": rows, "of_rows": total, "saat": A.hours, "hours": round(hours, 2), "save_every": 4 if A.cpu else max(20, int(900 / max(M["s_per_step"], .01))), "projected_hours": round(total_h, 2), "safe_hours": SAFE}
    clock = lambda h: time.strftime("%H:%M", time.gmtime(time.time() + (h + 3) * 3600)); a, b = M["gpu_peak_gb"], M["gpu_total_gb"]
    say("\nGPU belleği: en çok %s GB / %s GB kullanıldı%s" % (a, b, " — sınıra yakın; yetmezse eğitim kendisi yavaş yola geçer." if a > .9 * b else ".") if a else "\nGPU belleği: ölçülemedi (GPU yok).")
    say("Şimdi 5, 6, 7 ve 8 numaralı hücrelere arka arkaya basarsanız (sıraya girerler) eğitim yaklaşık %s'de biter (Türkiye saati); her şey yaklaşık %.1f saat sürer." % (clock(end6), total_h))
    if total_h > SAFE:
        (R / "plan_refused.json").write_text(json.dumps(plan, indent=1)); less = round(A.hours - (total_h - SAFE) - .1, 1); long = "OLMADI — bu plan çok uzun: her şey yaklaşık %.1f saat sürer, güvenli sınır %.1f saat; Colab oturumu iş bitmeden kapanabilir.\nNe yapmalı: " % (total_h, SAFE)
        sys.exit(long + ("3. hücrede SAAT = %.1f yazın, sonra 3. ve 4. hücreyi yeniden çalıştırın (deneme tekrarlanmaz)." % less if less >= .5 else "bugün eğitime başlamayın; bu GPU çok yavaş. Bu yazıyı geri gönderin."))
    pf.write_text(json.dumps(plan, indent=1))
    say("\nHAZIR — kurulum çalışıyor.\n  yol: %s · hız: saniyede %d parça (token); ikinci ölçüm %d\n  plan: %d satırla eğitim (elimizdekinin %%%d'i), yaklaşık %.1f saat; yaklaşık 15 dakikada bir Drive'a kayıt\n  sınav: iki kez, her biri yaklaşık %d dakika\n  Zamanınız daha azsa: 3. hücrede SAAT sayısını küçültün, 3. ve 4. hücreyi yeniden çalıştırın; deneme tekrarlanmaz."
        % (M["mode"], tps, M["tokens_per_s_resumed"], rows, round(100 * rows / total), hours, max(1, round((exam + load) * 60))))


def the_plan(A):
    f = paths(A) / "plan.json"
    if not f.exists(): sys.exit("Önce 4 numaralı hücreyi çalıştırın; sonunda HAZIR yazmalı.")
    p = json.loads(f.read_text())
    A.bs, A.gen_bs = p["bs"], p["gen_bs"]
    if p["base"] != A.base: sys.exit("Bu isimle başka bir model denenmiş (%s). Yeni bir isim verin." % p["base"])
    return p


def answers(A, when):
    R = paths(A); p = the_plan(A); f, P = panel(A); out = pull(R, when + ".jsonl"); have = sum(1 for _ in open(out, encoding="utf-8")) if out.exists() else 0
    if when == "after" and not finished(R): sys.exit("Eğitim daha bitmemiş: önce 6 numaralı hücreyi çalıştırın.")
    if have < len(P):
        need_gpu(A); c = gen_cmd(A, p["mode"], out, f, R if when == "after" else None, 0, 2 if when == "before" else 0); go = lambda: run(c, R / (when + ".log"), [(out, R / out.name)]); rc, txt = go()
        if rc and FULL.search(txt): say("  Daha küçük parçalarla sürüyor (yazılmış cevaplar kalır)."); c[c.index("--bs") + 1] = max(1, A.gen_bs // 4); rc, txt = go()
        if rc: sys.exit("OLMADI — %s.\nNe yapmalı: bu hücreyi bir kez daha çalıştırın; yazılmış cevaplar kalır. Yine olmazsa 8 numaralı hücreyi çalıştırın ve çıkan küçük dosyayı gönderin." % why(rc, txt))
    put(out, R / out.name, 3); return R, f, P, out


def before(A):
    from edu_eval import BAR, BAR_TR
    R = paths(A); g = R / "bar.json"
    if not g.exists(): g.write_text(json.dumps({"bar": BAR, "written": time.strftime("%Y-%m-%d %H:%M:%S"), "trained": finished(R)}))
    say("Bu henüz sonuç değildir; sınavın şartlarıdır:\n" + "\n".join(BAR_TR) + "\n"); R, f, P, out = answers(A, "before"); say("Eğitimden ÖNCEKİ cevaplar kaydedildi.")


def train(A):
    R = paths(A); p = the_plan(A); done = "Eğitim zaten bitmiş; 7 numaralı hücreye geçin."
    if finished(R): say(done); return
    if finished(LOC) and put(LOC / "adapter", R / "adapter", 3): say("Eğitilen model bu makinede duruyordu; Drive'a yazıldı. " + done); return
    need_gpu(A)
    say("Eğitim: %d satır, yaklaşık %.1f saat. Colab koparsa hücreleri 1'den başlayarak yeniden çalıştırın; kaldığı yerden sürer.\n«loss» satırdan satıra inip çıkabilir; bir saat sonra baştakinden küçük olması yeter." % (p["rows"], p["hours"]))
    go = lambda: run(train_cmd(A, p["mode"], LOC, p["rows"], 0, p["save_every"], 1 if A.cpu else 20) + ["--mirror", R], R / "train.log", [(LOC / n, R / n) for n in ("speed.jsonl", "args.json", "log.jsonl")]); rc, txt = go()
    if rc and FULL.search(txt) and p["mode"] == "fp16":      # the same step would fail again: go on from the last checkpoint with less memory
        p["mode"] = "fp16-gc"; p["bs"] = A.bs = min(A.bs, 4); p["mode_changed"] = "GPU memory ran out"; (R / "plan.json").write_text(json.dumps(p, indent=1)); put(LOC / "train.log", R / "train_memory.log")
        say("Son kayıttan, daha az bellek isteyen (daha yavaş) yolla sürüyor."); rc, txt = go()
    if rc == 5 or not rc and not finished(R): sys.exit("OLMADI — eğitim bitti ama model Drive'a yazılamadı. Model bu makinede duruyor; sayfayı KAPATMAYIN.\nNe yapmalı: Drive'da boş yer açın ve çöp kutusunu boşaltın, sonra 1, 3 ve 6 numaralı hücreleri çalıştırın.")
    if rc: sys.exit("OLMADI — eğitim durdu: %s.\nNe yapmalı: bu hücreyi bir kez daha çalıştırın; son kayıttan sürer. Yine durursa 8 numaralı hücreyi çalıştırın ve çıkan küçük dosyayı gönderin." % why(rc, txt))
    m = re.search(r"stopped at step (\d+) of (\d+)", txt); say("Eğitim bitti." + (" Süre dolduğu için %s / %s adımda durdu; model kaydedildi ve sınanabilir." % m.groups() if m else ""))


def after(A):
    R, f, P, out = answers(A, "after")
    bf = pull(R, "before.jsonl")
    if not bf.exists(): sys.exit("«Önce» sınavı yok: 5 numaralı hücreyi çalıştırın.")
    rc, txt = run(["edu_eval.py", "verdict", "--panel", f, "--before", bf, "--after", out, "--out", R / "verdict.json"], R / "verdict.log")
    if rc: sys.exit("OLMADI — geri gönderin: %s" % (R / "verdict.log"))
    J = json.loads((R / "verdict.json").read_text(encoding="utf-8")); b, a = ({json.loads(l)["id"]: json.loads(l)["pred"] for l in open(w, encoding="utf-8")} for w in (bf, out)); L = [J["text"], "", "BİRKAÇ CEVAP (okuyun, siz de yargılayın)"]
    for t in ("why", "fix", "hint", "irab", "why", "fix"):
        r = next((r for r in P if r["task"] == t and r["id"] in a and not r.get("_shown") and r["lang"] in ("tr", "ar")), None)
        if r: r["_shown"] = 1; L += ["", "— " + (r.get("user") or "Kelime: " + r["word"]).replace("\n", " | ")[:400], "  önce : " + b.get(r["id"], "")[:300].replace("\n", " "), "  sonra: " + a[r["id"]][:300].replace("\n", " "), "  doğru: " + r["output"][:300]]
    (R / "karar.txt").write_text("\n".join(L) + "\n", encoding="utf-8"); say("\n".join(L))
    say("\n" + ("KARAR: GEÇTİ — dört şartın dördü de sağlandı." if J["tests"]["bar"]["passed"] else "KARAR: KALDI — dört şartın hepsi sağlanmadı. Model bazı işleri öğrenmiş olabilir; yukarıdaki liste bunu gösterir. Bu da işe yarar bir cevaptır.") + "\nŞimdi 8 numaralı hücre.")


def pack(A):
    """two files: a small one to send (answers, verdict, logs), a large one that stays on Drive (the same and the trained part). No GPU is needed"""
    R = paths(A); O = pathlib.Path(A.home) / "out"; small, big = O / (A.name + "_sonuc.zip"), O / (A.name + "_return.zip"); C = [c for c in ckpts(R) + ckpts(LOC) if whole(c, False)]; F = {p.name: p for p in sorted((p for d in (LOC, R) for p in d.glob("*") if p.is_file()), key=lambda p: p.stat().st_size)}      # the longer of two copies
    for out in (small, big):
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
            for n, p in F.items(): z.write(p, n)
            if out == small: continue
            a = R / "adapter" if finished(R) else LOC / "adapter" if finished(LOC) else None
            if a:
                for p in sorted(a.glob("*")): z.write(p, "adapter/" + p.name)
            elif C:      # training did not finish: the last saved state goes along, so that the evening is not lost
                c = pathlib.Path(max(C, key=lambda c: int(c.rsplit("-", 1)[1])))
                for p in c.glob("adapter_*"): z.write(p, c.name + "/" + p.name)
                say("Eğitim bitmemiş: son kayıt (%s) büyük dosyaya kondu." % c.name)
    mb = lambda p: "%.1f MB" % (p.stat().st_size / 1e6); say("GÖNDERİN (küçük dosya): %s · %s" % (small, mb(small))); say("Drive'da KALSIN (büyük dosya, eğitilen parça): %s · %s. İstenirse bağlantısını paylaşırsınız." % (big, mb(big)))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["quick", "before", "train", "after", "pack"]); ap.add_argument("--home", required=True); ap.add_argument("--base", default="Qwen/Qwen3-1.7B"); ap.add_argument("--revision", help="the exact commit of the base model"); ap.add_argument("--name", default="edu1")
    ap.add_argument("--hours", type=float, default=2.5); ap.add_argument("--cpu", action="store_true"); ap.add_argument("--threads", type=int, default=0); ap.add_argument("--limit", type=int, default=0); ap.add_argument("--max-new", type=int, default=256)
    A = ap.parse_args(); globals()[A.cmd](A)
