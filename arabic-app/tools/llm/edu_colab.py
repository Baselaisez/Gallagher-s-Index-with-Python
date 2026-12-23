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
import argparse, json, os, pathlib, re, shutil, subprocess, sys, time, zipfile

HERE = pathlib.Path(__file__).resolve().parent
MODES = {"fp16": ["--fp16"], "fp16-gc": ["--fp16", "--gc"], "qlora": ["--qlora"], "cpu": []}
STEP = 16      # rows a training step; how many of them at a time (A.bs) is chosen by the memory trial
SAFE = 4.0      # hours for the whole evening, cells 4 to 8. A choice, not a measurement: Colab promises the free GPU for no fixed time
FULL = re.compile("out of (?:GPU )?memory|OutOfMemory", re.I)


def say(*a): print(*a, flush=True)


def run(cmd, log=None):
    """a child process: its lines are shown as they come and kept; → (exit code, text)"""
    p = subprocess.Popen([sys.executable] + [str(c) for c in cmd], cwd=str(HERE), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace"); L = []
    keep = open(log, "w", encoding="utf-8") if log else None      # line by line: a killed step leaves its log
    for l in p.stdout:
        L.append(l); m = re.search(r"speed: (\{.*\})", l)
        if keep: keep.write(l); keep.flush()
        if m:
            d = json.loads(m.group(1))
            if "loss" in d: print("    adım %d / %d · loss %.3f · saniyede %d token · kalan %.2f saat (hours_left)" % (d["step"], d["of"], d["loss"], d["tokens_per_s"], d["hours_left"]), flush=True)
        elif re.search(r"resuming|base model revision|examples|trainable|adapter →|generate:|  \d+ / \d+|!!|Error|error:|GPU memory|  bellek:", l): print("   ", l.rstrip()[:200], flush=True)
    p.wait()
    if keep: keep.close()
    return p.returncode, "".join(L)


def why(rc, txt):
    """what a failed step says of itself; a process that was killed says nothing, so it is said here"""
    e = re.findall(r"!!.*|\w*Error.*", txt)
    if e: return e[-1][:200]
    if rc in (-9, 137): return "program mesaj vermeden KAPATILDI (kod %s): bilgisayarın belleği (RAM) dolmuş ya da Colab onu durdurmuş" % rc
    return "program mesaj vermeden kapandı (kod %s)" % rc


def paths(A):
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
    R = paths(A); pf = R / "plan.json"
    if (R / "measured.json").exists():      # measured before: only the plan is made again, with today's SAAT — unless training has begun
        if pf.exists() and (list(R.glob("checkpoint-*")) or (R / "adapter").exists()): say("HAZIR — eğitim daha önce başlamış; eski planla sürecek (SAAT değişikliği artık etki etmez):", pf.read_text()); return
        say("Hızlı deneme daha önce yapılmış; plan bugünkü SAAT ile yeniden yazılıyor."); make_plan(A, R, json.loads((R / "measured.json").read_text()), 0); return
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
        if rc == 0 and (tmp / "adapter").exists(): found = mode; break
        say("   bu yol olmadı: " + why(rc, txt)); say("   → sıradaki yol deneniyor" if mode not in ("cpu", "qlora") else "   → denenecek başka yol yok")
    txt0 = txt
    if not found: sys.exit("OLMADI — hiçbir yol çalışmadı. Son sebep: %s.\nNe yapmalı: Çalışma zamanı → «Çalışma zamanını yeniden başlat», sonra hücreleri baştan bir kez daha çalıştırın. Yine olmazsa bu klasördeki quick_*.log dosyalarını geri gönderin: %s" % (why(rc, txt), R))
    sp = [json.loads(l) for l in open(tmp / "speed.jsonl")]; tps = sp[-1]["tokens_per_s"]; per = sp[-1]["s_per_step"]; m = re.search(r"train examples (\d+).*?([\d.]+) M tokens", txt); mean = float(m.group(2)) * 1e6 / int(m.group(1))
    say("\n2/4 · Yarıda kalma denemesi: aynı eğitim kapandığı yerden sürüyor mu?")
    rc, txt = run(train_cmd(A, found, tmp, 1200, n2, n1, 1 if A.cpu else 5), R / "quick_resume.log")
    if rc or "resuming from" not in txt or "checkpoint-%d" % n1 not in txt: sys.exit("OLMADI — kaldığı yerden sürdüremedi (%s). Geri gönderin: %s" % (why(rc, txt) if rc else "kayıt bulunamadı", R / "quick_resume.log"))
    say("   evet, sürüyor."); say("\n3/4 · Cevap yazma denemesi"); t1 = time.time(); g = tmp / "try.jsonl"; k = 4 if A.cpu else 32
    rc, txt = run(gen_cmd(A, found, g, f, tmp, k), R / "quick_generate.log")
    if rc: sys.exit("OLMADI — cevap yazamadı (%s). Geri gönderin: %s" % (why(rc, txt), R / "quick_generate.log"))
    secs = time.time() - t1; say("\n4/4 · Sınav kâğıdını okuma denemesi")
    rc, txt = run(["edu_eval.py", "score", "--panel", f, "--pred", g, "--out", tmp / "try.json"], R / "quick_score.log")
    if rc: sys.exit("OLMADI — puanlama çalışmadı. Geri gönderin: %s" % (R / "quick_score.log"))
    tps2 = [json.loads(l) for l in open(tmp / "speed.jsonl")][-1]["tokens_per_s"]; mem = re.search(r"most GPU memory used: ([\d.]+) GB of ([\d.]+) GB", txt0); big = max(T.get("train_gb") or 0, T.get("gen_gb") or 0)
    M = {"mode": found, "bs": A.bs, "gen_bs": A.gen_bs, "memory_trial": T, "tokens_per_s": tps, "tokens_per_s_resumed": tps2, "s_per_step": per, "mean_tokens": round(mean), "exam_hours": secs / k * len(P) / 3600, "gpu_peak_gb": max(big, float(mem.group(1))) if mem else None, "gpu_total_gb": float(mem.group(2)) if mem else None,
         "base": A.base, "revision_asked": A.revision, "revision_used": (re.findall(r"base model revision: (\w{40})", txt0) or [None])[-1], "quick_minutes": round((time.time() - t0) / 60, 1)}
    (R / "measured.json").write_text(json.dumps(M, indent=1)); shutil.rmtree(tmp, ignore_errors=True); make_plan(A, R, M, (time.time() - t0) / 3600)


def make_plan(A, R, M, spent):
    """how many rows fit into SAAT, when it will end, and whether that is safe → plan.json, or a refusal"""
    total = sum(1 for _ in open(HERE / "data/edu_train.jsonl", encoding="utf-8")); tps, mean, exam = M["tokens_per_s"], M["mean_tokens"], M["exam_hours"]; pf = R / "plan.json"; pf.unlink(missing_ok=True)
    rows = 24 if A.cpu else min(total, int(tps * A.hours * 3600 * .92 / mean)); hours = rows * mean / max(tps, 1) / 3600; end6 = exam * 1.5 + hours + .1; whole = spent + end6 + exam + .1      # × 1.5: the first exam has two worked examples in front of each question; .1 h: loading
    plan = {**M, "rows": rows, "of_rows": total, "saat": A.hours, "hours": round(hours, 2), "save_every": 4 if A.cpu else max(20, int(600 / max(M["s_per_step"], .01))), "projected_hours": round(whole, 2), "safe_hours": SAFE}
    clock = lambda h: time.strftime("%H:%M", time.gmtime(time.time() + (h + 3) * 3600)); a, b = M["gpu_peak_gb"], M["gpu_total_gb"]
    say("\nGPU belleği: en çok %s GB / %s GB kullanıldı%s" % (a, b, " — sınıra yakın; yetmezse eğitim kendisi yavaş yola geçer." if a > .9 * b else ".") if a else "\nGPU belleği: ölçülemedi (GPU yok).")
    say("5. ve 6. hücreyi hemen arka arkaya çalıştırırsanız eğitim yaklaşık %s'de biter (Türkiye saati); her şey yaklaşık %.1f saat sürer." % (clock(end6), whole))
    if whole > SAFE:
        (R / "plan_refused.json").write_text(json.dumps(plan, indent=1)); less = round(A.hours - (whole - SAFE) - .1, 1); long = "OLMADI — bu plan çok uzun: her şey yaklaşık %.1f saat sürer, güvenli sınır %.1f saat; Colab oturumu iş bitmeden kapanabilir.\nNe yapmalı: " % (whole, SAFE)
        sys.exit(long + ("3. hücrede SAAT = %.1f yazın, sonra 3. ve 4. hücreyi yeniden çalıştırın (deneme tekrarlanmaz)." % less if less >= .5 else "bugün eğitime başlamayın; bu GPU çok yavaş. Bu yazıyı geri gönderin."))
    pf.write_text(json.dumps(plan, indent=1))
    say("\nHAZIR — kurulum çalışıyor.\n  yol: %s · hız: saniyede %d parça (token); ikinci ölçüm %d\n  plan: %d satırla eğitim (elimizdekinin %%%d'i), yaklaşık %.1f saat; her 10 dakikada bir Drive'a kayıt\n  sınav: iki kez, her biri yaklaşık %d dakika\n  Zamanınız daha azsa: 3. hücrede SAAT sayısını küçültün, 3. ve 4. hücreyi yeniden çalıştırın; deneme tekrarlanmaz."
        % (M["mode"], tps, M["tokens_per_s_resumed"], rows, round(100 * rows / total), hours, max(1, round(exam * 60))))


def the_plan(A):
    f = paths(A) / "plan.json"
    if not f.exists(): sys.exit("Önce hızlı deneme hücresini çalıştırın.")
    p = json.loads(f.read_text())
    A.bs, A.gen_bs = p["bs"], p["gen_bs"]
    if p["base"] != A.base: sys.exit("Bu isimle başka bir model denenmiş (%s). Yeni bir isim verin." % p["base"])
    return p


def answers(A, when):
    R = paths(A); p = the_plan(A); f, P = panel(A); out = R / (when + ".jsonl"); have = sum(1 for _ in open(out)) if out.exists() else 0
    if when == "after" and not (R / "adapter").exists(): sys.exit("Eğitim daha bitmemiş: önce eğitim hücresini çalıştırın.")
    if have < len(P):
        c = gen_cmd(A, p["mode"], out, f, R if when == "after" else None, 0, 2 if when == "before" else 0); rc, txt = run(c, R / (when + ".log"))
        if rc and FULL.search(txt): say("  GPU belleği yetmedi; daha küçük parçalarla sürüyor (yazılmış cevaplar kalır)."); c[c.index("--bs") + 1] = max(1, A.gen_bs // 4); rc, txt = run(c, R / (when + ".log"))
        if rc: sys.exit("OLMADI — %s.\nNe yapmalı: bu hücreyi bir kez daha çalıştırın; yazılmış cevaplar kalır. Yine olmazsa geri gönderin: %s" % (why(rc, txt), R / (when + ".log")))
    return R, f, P, out


def before(A):
    from edu_eval import BAR, BAR_TR
    R = paths(A); g = R / "bar.json"
    if not g.exists(): g.write_text(json.dumps({"bar": BAR, "written": time.strftime("%Y-%m-%d %H:%M:%S"), "trained": (R / "adapter").exists()}))
    say("\n".join(BAR_TR) + "\n"); R, f, P, out = answers(A, "before"); say("Eğitimden ÖNCEKİ cevaplar kaydedildi:", out)


def train(A):
    R = paths(A); p = the_plan(A)
    if (R / "adapter").exists(): say("Eğitim zaten bitmiş; sınav hücresine geçin."); return
    say("Eğitim: %d satır, yaklaşık %.1f saat. «hours_left» kalan saati gösterir. Colab koparsa hücreleri baştan yeniden çalıştırın; kaldığı yerden sürer." % (p["rows"], p["hours"]))
    rc, txt = run(train_cmd(A, p["mode"], R, p["rows"], 0, p["save_every"], 1 if A.cpu else 20), R / "train.log")
    if rc and FULL.search(txt) and p["mode"] == "fp16":      # the same step would fail again: go on from the last checkpoint with less memory
        p["mode"] = "fp16-gc"; p["bs"] = A.bs = min(A.bs, 4); p["mode_changed"] = "GPU memory ran out"; (R / "plan.json").write_text(json.dumps(p, indent=1)); shutil.copy(R / "train.log", R / "train_memory.log")
        say("GPU belleği yetmedi. Son kayıttan, daha az bellek isteyen (daha yavaş) yolla sürüyor."); rc, txt = run(train_cmd(A, p["mode"], R, p["rows"], 0, p["save_every"], 20), R / "train.log")
    if rc: sys.exit("OLMADI — eğitim durdu: %s.\nNe yapmalı: bu hücreyi bir kez daha çalıştırın; son kayıttan sürer. Yine durursa geri gönderin: %s" % (why(rc, txt), R / "train.log"))
    m = re.search(r"stopped at step (\d+) of (\d+)", txt); say("Eğitim bitti." + (" Süre dolduğu için %s / %s adımda durdu; model kaydedildi ve sınanabilir." % m.groups() if m else ""))


def after(A):
    R, f, P, out = answers(A, "after")
    if not (R / "before.jsonl").exists(): sys.exit("«Önce» sınavı yok: o hücreyi çalıştırın.")
    rc, txt = run(["edu_eval.py", "verdict", "--panel", f, "--before", R / "before.jsonl", "--after", out, "--out", R / "verdict.json"], R / "verdict.log")
    if rc: sys.exit("OLMADI — geri gönderin: %s" % (R / "verdict.log"))
    J = json.loads((R / "verdict.json").read_text(encoding="utf-8")); b, a = ({json.loads(l)["id"]: json.loads(l)["pred"] for l in open(R / (w + ".jsonl"), encoding="utf-8")} for w in ("before", "after")); L = [J["text"], "", "BİRKAÇ CEVAP (okuyun, siz de yargılayın)"]
    for t in ("why", "fix", "hint", "irab", "why", "fix"):
        r = next((r for r in P if r["task"] == t and r["id"] in a and not r.get("_shown") and r["lang"] in ("tr", "ar")), None)
        if r: r["_shown"] = 1; L += ["", "— " + (r.get("user") or "Kelime: " + r["word"]).replace("\n", " | ")[:400], "  önce : " + b.get(r["id"], "")[:300].replace("\n", " "), "  sonra: " + a[r["id"]][:300].replace("\n", " "), "  doğru: " + r["output"][:300]]
    (R / "karar.txt").write_text("\n".join(L) + "\n", encoding="utf-8"); say("\n".join(L))


def pack(A):
    R = paths(A); out = pathlib.Path(A.home) / "out" / (A.name + "_return.zip")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(R.glob("*")):
            if p.is_file(): z.write(p, p.name)
        for p in sorted((R / "adapter").glob("*")): z.write(p, "adapter/" + p.name)
        C = sorted(R.glob("checkpoint-*"), key=lambda p: int(p.name.split("-")[1]))
        if C and not (R / "adapter").exists():      # training did not finish: the last saved state goes along, so that the evening is not lost
            for p in C[-1].glob("adapter_*"): z.write(p, C[-1].name + "/" + p.name)
            say("Eğitim bitmemiş: son kayıt (%s) da dosyaya kondu." % C[-1].name)
    say("GERİ GÖNDERİLECEK TEK DOSYA:", out, "%.0f MB" % (out.stat().st_size / 1e6))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["quick", "before", "train", "after", "pack"]); ap.add_argument("--home", required=True); ap.add_argument("--base", default="Qwen/Qwen3-1.7B"); ap.add_argument("--revision", help="the exact commit of the base model"); ap.add_argument("--name", default="edu1")
    ap.add_argument("--hours", type=float, default=2.5); ap.add_argument("--cpu", action="store_true"); ap.add_argument("--threads", type=int, default=0); ap.add_argument("--limit", type=int, default=0); ap.add_argument("--max-new", type=int, default=256)
    A = ap.parse_args(); globals()[A.cmd](A)
