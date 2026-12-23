"""Downloadable Machine Packager for Muwajjahāt / Müveccehât Machine (v1.9).

Builds three standalone, downloadable distributions under `dist/`:
1. `Muwajjahat-Machine-v1.9-Portable.zip`: Complete self-contained source + cached data
   (`khunaji_jumal.txt`, `source_citations.json`, `qiyas_14400_summary.json`, `ml_report.json`,
   `school_comparison.json`, `independent_audit.json`, `kalam_quotes.json`, `rule_quotes.json`) + Windows (`Baslat_Mantik_Makinesi.bat`), macOS/Linux
   (`start_machine.sh`), and PyInstaller (`build_exe.bat`) launchers.
2. `Muwajjahat_Offline_Machine_v1.9.html`: Zero-install single HTML application containing
   all 43,200 evaluated syllogism verdicts (14,400 × 3 historical schools) + interactive 15x15 Heatmap,
   live 3-Circle Venn SVG, Offline Tahlîl synthesizer, Yazma/Dark theme toggle,
   60 Immediate Inferences + live SVG Square of Opposition, 8 Vahdet-i Semâniye presets,
   7 Zabt Trees, 50 Cases, 14 Mugâlata, 37 Glossary terms, and Semerkandî Dawr checker.
3. `Muwajjahat_Kulliyati_v1.9.md`: Full bilingual Markdown compendium.
"""

from __future__ import annotations

import json
import sys
import zipfile
from pathlib import Path
from typing import Any

from .exporter import export_full_compendium_markdown
from .immediate import ImmediateInferenceEngine
from .kalam_critique import CLASSICAL_CASES
from .modalities import ALL_CORE_MODALITY_IDS, MODALITIES
from .mugalata import LOGIC_GLOSSARY, MUGALATA_CATALOG
from .propositions import Form, Proposition
from .sahaif_and_risaleler import SahaifOntologyEngine
from .syllogism import Figure, LogicSchool, QiyasEngine, Syllogism
from .umur_amme import QUESTIONS as UMUR_QUESTIONS
from .umur_amme import STATUS_NOTE, get_question
from .vahdet_and_tahlil import VAHDET_PRESETS
from .zabt import ZabtVecihleriEngine

PACKAGE_VERSION = "1.9"
if getattr(sys, "frozen", False):
    DEFAULT_PROJECT_ROOT = Path(getattr(sys, "_MEIPASS", Path(sys.executable).resolve().parent))
    DEFAULT_DIST_DIR = Path(sys.executable).resolve().parent / "dist"
else:
    DEFAULT_PROJECT_ROOT = Path(__file__).resolve().parents[2]
    DEFAULT_DIST_DIR = DEFAULT_PROJECT_ROOT / "dist"


def _safe_json_for_script(obj: Any) -> str:
    """Serialize to JSON safely for inline <script> embedding (escapes '</')."""
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")


_BAT_LAUNCHER = """@echo off
chcp 65001 >nul
title Muwajjahat / Muveccehat Makinesi v1.9
cd /d "%~dp0"
if not exist ".venv\\Scripts\\python.exe" (
    echo [1/2] Python sanal ortami olusturuluyor (.venv)...
    python -m venv .venv
    ".venv\\Scripts\\pip.exe" install -e .
)
echo [2/2] Mantik Makinesi Web Arayuzu baslatiliyor: http://127.0.0.1:8000
start "" "http://127.0.0.1:8000"
".venv\\Scripts\\python.exe" -m muwajjahat_machine serve --host 127.0.0.1 --port 8000
pause
"""

_SH_LAUNCHER = """#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
if [ ! -d ".venv" ]; then
  echo "[1/2] Creating Python virtual environment (.venv)..."
  python3 -m venv .venv
  .venv/bin/pip install -e .
fi
echo "[2/2] Starting Muwajjahat / Muveccehat Machine at http://127.0.0.1:8000"
.venv/bin/python -m muwajjahat_machine serve --host 127.0.0.1 --port 8000
"""

_BUILD_EXE_BAT = """@echo off
chcp 65001 >nul
cd /d "%~dp0"
if not exist ".venv\\Scripts\\python.exe" python -m venv .venv
".venv\\Scripts\\pip.exe" install -e . pyinstaller
".venv\\Scripts\\pyinstaller.exe" --onefile --clean --noconfirm --name "MuwajjahatMakinesi" ^
  --paths "src" ^
  --collect-submodules "muwajjahat_machine" ^
  --collect-submodules "uvicorn" ^
  --hidden-import "sklearn.tree._utils" ^
  --hidden-import "sklearn.utils._typedefs" ^
  --hidden-import "sklearn.neighbors._partition_nodes" ^
  --hidden-import "sklearn.utils._heap" ^
  --hidden-import "sklearn.utils._sorting" ^
  --hidden-import "sklearn.utils._vector_sentinel" ^
  --add-data "src\\muwajjahat_machine\\web\\static;muwajjahat_machine\\web\\static" ^
  --add-data "data;data" ^
  src\\muwajjahat_machine\\__main__.py
echo Tek dosya EXE hazir: dist\\MuwajjahatMakinesi.exe
pause
"""


def _encode_14400_moods() -> dict[str, Any]:
    """Encode all 43,200 syllogisms (14,400 × 3 schools) into a compact base + sparse-delta lookup table."""
    all_mod_ids = list(MODALITIES.keys())
    mod_to_idx = {mid: idx for idx, mid in enumerate(all_mod_ids)}
    q_sg = QiyasEngine(school=LogicSchool.SHAMSIYYA_GELENBEVI)
    q_qd = QiyasEngine(school=LogicSchool.QUDAMA)
    q_fr = QiyasEngine(school=LogicSchool.FARABI_IMKAN)
    fallacy_vocab: list[str] = []
    fallacy_map: dict[str, int] = {}
    tokens: list[str] = []
    qudama_delta: dict[str, str] = {}
    farabi_delta: dict[str, str] = {}
    forms = (Form.A, Form.E, Form.I, Form.O)

    def _to_token(res) -> str:
        if res.is_productive and res.conclusion is not None:
            return f"P{res.conclusion.form.value}{mod_to_idx[res.conclusion.modality.id]}"
        fcode = res.fallacy_code or "STERILE"
        if fcode not in fallacy_map:
            fallacy_map[fcode] = len(fallacy_vocab)
            fallacy_vocab.append(fcode)
        return f"S{fallacy_map[fcode]}"

    for fig_no in (1, 2, 3, 4):
        fig = Figure(fig_no)
        for mf in forms:
            for mjf in forms:
                for mm in ALL_CORE_MODALITY_IDS:
                    for mjm in ALL_CORE_MODALITY_IDS:
                        if fig == Figure.FIRST:
                            minor, major = Proposition.make("S", "M", mf, mm), Proposition.make("M", "P", mjf, mjm)
                        elif fig == Figure.SECOND:
                            minor, major = Proposition.make("S", "M", mf, mm), Proposition.make("P", "M", mjf, mjm)
                        elif fig == Figure.THIRD:
                            minor, major = Proposition.make("M", "S", mf, mm), Proposition.make("M", "P", mjf, mjm)
                        else:
                            minor, major = Proposition.make("M", "S", mf, mm), Proposition.make("P", "M", mjf, mjm)

                        syl = Syllogism(fig, minor, major)
                        idx = len(tokens)
                        t_sg = _to_token(q_sg.evaluate(syl))
                        t_qd = _to_token(q_qd.evaluate(syl))
                        t_fr = _to_token(q_fr.evaluate(syl))
                        tokens.append(t_sg)
                        if t_qd != t_sg:
                            qudama_delta[str(idx)] = t_qd
                        if t_fr != t_sg:
                            farabi_delta[str(idx)] = t_fr

    return {
        "core_ids": list(ALL_CORE_MODALITY_IDS),
        "all_mods": [
            {
                "id": mid,
                "code": MODALITIES[mid].label.code,
                "tr": MODALITIES[mid].label.tr,
                "ar": MODALITIES[mid].label.ar,
                "en": MODALITIES[mid].label.en,
            }
            for mid in all_mod_ids
        ],
        "fallacies": fallacy_vocab,
        "tokens": tokens,
        "qudama_delta": qudama_delta,
        "farabi_delta": farabi_delta,
    }


def _encode_60_immediate() -> dict[str, dict[str, Any]]:
    imm = ImmediateInferenceEngine()
    out: dict[str, dict[str, Any]] = {}
    for mid in ALL_CORE_MODALITY_IDS:
        for f in (Form.A, Form.E, Form.I, Form.O):
            p = Proposition.make("S", "P", f, mid)
            tan = imm.contradict(p)
            aks = imm.convert_simple(p)
            tan_obj = tan.contradictory
            if isinstance(tan_obj, Proposition):
                tan_tr = tan_obj.render("tr")
                tan_ar = tan_obj.render("ar")
                tan_en = tan_obj.render("en")
            else:
                tan_tr = tan_obj.render("tr")
                tan_ar = tan_obj.render("ar")
                tan_en = tan_obj.render("en")

            out[f"{f.value}:{mid}"] = {
                "prop_tr": p.render("tr"),
                "prop_ar": p.render("ar"),
                "tan_tr": tan_tr,
                "tan_ar": tan_ar,
                "tan_en": tan_en,
                "aks_ok": aks.converts,
                "aks_tr": aks.converse.render("tr") if aks.converts and aks.converse else "Mün‘akis Olmaz (Dönüşmez)",
                "aks_ar": aks.converse.render("ar") if aks.converts and aks.converse else "لا تنعكس",
                "aks_rule": aks.rule_tr,
            }
    return out


class MachinePackager:
    """Packages Muwajjahāt Machine as portable ZIP, zero-install Offline HTML, and Compendium."""

    def __init__(self, project_root: Path = DEFAULT_PROJECT_ROOT) -> None:
        self.project_root = Path(project_root)

    def build_portable_zip(self, out_path: Path | None = None) -> Path:
        target = Path(out_path) if out_path else (self.project_root / "dist" / f"Muwajjahat-Machine-v{PACKAGE_VERSION}-Portable.zip")
        target.parent.mkdir(parents=True, exist_ok=True)

        with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            # 1. Source package files (excluding __pycache__ / *.pyc)
            src_dir = self.project_root / "src" / "muwajjahat_machine"
            for fpath in sorted(src_dir.rglob("*")):
                if fpath.is_dir() or "__pycache__" in fpath.parts or fpath.suffix == ".pyc":
                    continue
                rel = fpath.relative_to(self.project_root).as_posix()
                zf.write(fpath, rel)

            # 2. Metadata & documentation
            for top_file in ("pyproject.toml", "README.md"):
                fp = self.project_root / top_file
                if fp.exists():
                    zf.write(fp, top_file)

            # 3. Actual cached non-PDF runtime data files
            data_dir = self.project_root / "data"
            for data_name in (
                "khunaji_jumal.txt",
                "source_citations.json",
                "qiyas_14400_summary.json",
                "ml_report.json",
                "school_comparison.json",
                "independent_audit.json",
                "kalam_quotes.json",
                "rule_quotes.json",
            ):
                dfp = data_dir / data_name
                if dfp.exists():
                    zf.write(dfp, f"data/{data_name}")

            # 4. Cross-platform one-click launchers
            zf.writestr("Baslat_Mantik_Makinesi.bat", _BAT_LAUNCHER)
            zf.writestr("start_machine.sh", _SH_LAUNCHER)
            zf.writestr("build_exe.bat", _BUILD_EXE_BAT)

        return target

    def build_offline_html(self, out_path: Path | None = None) -> Path:
        target = Path(out_path) if out_path else (self.project_root / "dist" / f"Muwajjahat_Offline_Machine_v{PACKAGE_VERSION}.html")
        target.parent.mkdir(parents=True, exist_ok=True)

        zeng = ZabtVecihleriEngine()
        payload = {
            "version": PACKAGE_VERSION,
            "qiyas_14400": _encode_14400_moods(),
            "immediate_60": _encode_60_immediate(),
            "vahdet_presets": list(VAHDET_PRESETS),
            "modalities": [
                {
                    "id": mid,
                    "code": MODALITIES[mid].label.code,
                    "tr": MODALITIES[mid].label.tr,
                    "ar": MODALITIES[mid].label.ar,
                    "en": MODALITIES[mid].label.en,
                    "kind": MODALITIES[mid].kind.value,
                    "definition_tr": MODALITIES[mid].definition_tr,
                    "definition_en": MODALITIES[mid].definition_en,
                }
                for mid in ALL_CORE_MODALITY_IDS
            ],
            "zabt_trees": [zeng.get_tree_dict(t["id"]) for t in zeng.list_trees()],
            "mugalata": [e.as_dict() for e in MUGALATA_CATALOG],
            "glossary": list(LOGIC_GLOSSARY),
            "cases": [c.as_dict() for c in CLASSICAL_CASES.values()],
            "umur": [get_question(q["id"]) for q in UMUR_QUESTIONS],
            "umur_note": STATUS_NOTE,
            "sahaif_taxonomy": SahaifOntologyEngine.get_sahaif_umuri_amme_taxonomy(),
        }
        embedded_json = _safe_json_for_script(payload)

        html = f"""<!DOCTYPE html>
<html lang="tr">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Müveccehât &amp; 14.400 Darblı Mantık Makinesi v{PACKAGE_VERSION} (Çevrimdışı Sürüm)</title>
  <style>
    :root {{ --bg:#0d131a; --card:#141d27; --card2:#1c2836; --border:#2b3a4b; --text:#eef3f8; --muted:#9bb0c4; --gold:#d4a853; --green:#2ecc71; --red:#e74c3c; }}
    body.light {{ --bg:#f6f1e5; --card:#fffdf8; --card2:#efe7d6; --border:#d6c8ad; --text:#1f1b16; --muted:#625645; --gold:#9b6b12; --green:#16794a; --red:#b92c2c; }}
    body.light .ar {{ color:#5c3d08; }}
    * {{ box-sizing:border-box; }}
    body {{ margin:0; background:var(--bg); color:var(--text); font-family:'Segoe UI',system-ui,sans-serif; line-height:1.5; }}
    header {{ padding:16px 22px; background:var(--card); border-bottom:1px solid var(--border); display:flex; justify-content:space-between; flex-wrap:wrap; gap:12px; align-items:center; }}
    h1 {{ margin:0; font-size:1.2rem; color:var(--gold); }}
    .sub {{ color:var(--muted); font-size:0.84rem; }}
    nav {{ display:flex; flex-wrap:wrap; gap:6px; }}
    button {{ background:var(--card2); color:var(--text); border:1px solid var(--border); border-radius:8px; padding:7px 11px; cursor:pointer; font-weight:600; font-size:0.84rem; }}
    button.active, button.primary {{ background:var(--gold); color:#0c1117; border-color:var(--gold); }}
    main {{ max-width:1320px; margin:18px auto; padding:0 16px; }}
    .panel {{ display:none; }} .panel.active {{ display:block; }}
    .card {{ background:var(--card); border:1px solid var(--border); border-radius:12px; padding:16px; margin-bottom:16px; }}
    .grid2 {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(320px,1fr)); gap:16px; }}
    .grid3 {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(170px,1fr)); gap:10px; }}
    input, select, textarea {{ width:100%; background:var(--card2); color:var(--text); border:1px solid var(--border); border-radius:8px; padding:8px; font-family:inherit; }}
    .box {{ background:var(--card2); border:1px solid var(--border); border-radius:8px; padding:10px; margin-top:8px; }}
    .badge {{ display:inline-block; font-size:0.75rem; padding:2px 8px; border-radius:999px; background:rgba(212,168,83,0.18); color:var(--gold); }}
    .ar {{ direction:rtl; font-family:'Amiri','Traditional Arabic',serif; font-size:1.05rem; color:#f4e6c8; margin:4px 0; }}
    table {{ width:100%; border-collapse:collapse; margin-top:8px; font-size:0.84rem; }}
    th, td {{ border-bottom:1px solid var(--border); padding:6px 7px; text-align:left; }}
    .hm {{ display:grid; grid-template-columns:repeat(16, minmax(28px,1fr)); gap:2px; font-size:0.7rem; margin-top:10px; overflow-x:auto; }}
    .hc {{ padding:4px 2px; text-align:center; border-radius:4px; cursor:pointer; font-weight:700; }}
    .hp {{ background:rgba(46,204,113,0.22); color:#2ecc71; }}
    .hs {{ background:rgba(231,76,60,0.16); color:#e74c3c; }}
  </style>
</head>
<body>
  <header>
    <div>
      <h1>Müveccehât &amp; 14.400 Darblı Mantık Makinesi v{PACKAGE_VERSION} (Çevrimdışı Sürüm)</h1>
      <div class="sub">Kurulumsuz Tek Dosya · 43.200 Mezheb Hükmü (14.400 × 3) &amp; 15×15 Matris · 60 Tenâkuz/Aks · 8 Vahdet · 7 Zabt · 50 Vaka · 14 Mugâlata · 37 Sözlük</div>
    </div>
    <nav id="nav-tabs">
      <button class="active" data-tab="qiyas">Kıyâs Kurucu (43.200 Hüküm)</button>
      <button data-tab="imm">Tenâkuz, Aks &amp; Vahdet-i Semâniye</button>
      <button data-tab="zabt">Zabt Vecihleri (7 Ağaç)</button>
      <button data-tab="mods">15 Müveccehât</button>
      <button data-tab="cases">50 Kelâm/Felsefe Vakası</button>
      <button data-tab="umur">Umûr-ı Âmme</button>
      <button data-tab="mugalata">14 Mugâlata &amp; 37 Sözlük</button>
      <button data-tab="dawr">Semerkandî Devr/Teselsül</button>
      <button id="theme-btn" title="Gece / Yazma Tema">📜 Yazma</button>
    </nav>
  </header>
  <main>
    <section id="tab-qiyas" class="panel active">
      <div class="card">
        <h3>3 Mezhebli 14.400-Darblı (43.200 Hükmî) Çevrimdışı Kıyâs Motoru</h3>
        <div class="grid3">
          <div><label>Mezheb / School</label><select id="oq-school"><option value="shamsiyya_gelenbevi">Şemsiyye / Gelenbevî (8 Râbiʿ)</option><option value="qudama">Kudemâ (5 Râbiʿ)</option><option value="farabi_imkan">Fârâbî (İmkân İtibârı)</option></select></div>
          <div><label>Şekl</label><select id="oq-fig"><option value="1">1 — Evvel</option><option value="2">2 — Sânî</option><option value="3">3 — Sâlis</option><option value="4">4 — Râbi‘</option></select></div>
          <div><label>Asgar (S)</label><input id="oq-s" value="İnsan" /></div>
          <div><label>Evsat (M)</label><input id="oq-m" value="Kâtip" /></div>
          <div><label>Ekber (P)</label><input id="oq-p" value="Hareket eden" /></div>
          <div><label>Suğrâ Kemiyet/Keyfiyet</label><select id="oq-mf"><option>A</option><option>E</option><option>I</option><option>O</option></select></div>
          <div><label>Suğrâ Ciheti</label><select id="oq-mm"></select></div>
          <div><label>Kübrâ Kemiyet/Keyfiyet</label><select id="oq-mjf"><option>A</option><option>E</option><option>I</option><option>O</option></select></div>
          <div><label>Kübrâ Ciheti</label><select id="oq-mjm"></select></div>
        </div>
        <div class="grid2" style="margin-top:12px;">
          <div id="oq-out" class="box"></div>
          <div id="oq-venn" class="box" style="text-align:center;"></div>
        </div>
        <div class="box" style="margin-top:12px;">
          <strong>Çevrimdışı Tahlîl-i Kıyâs (Hedef Netîceden Tersine Öncül Arama):</strong>
          <div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:8px;align-items:center;">
            <select id="ot-f" style="width:76px;"><option>A</option><option>E</option><option>I</option><option>O</option></select>
            <select id="ot-mod" style="max-width:260px;"></select>
            <button id="ot-btn" class="primary">Geçerli Öncülleri Bul</button>
          </div>
          <div id="ot-out" style="margin-top:8px;font-size:0.84rem;"></div>
        </div>
        <h4 style="margin:14px 0 4px;">Canlı 15×15 Muhtelitât Haritası (Seçili Şekl ve Formlar)</h4>
        <div id="oq-hm" class="hm"></div>
      </div>
    </section>

    <section id="tab-imm" class="panel">
      <div class="grid2">
        <div class="card">
          <h3>60 Kaziyye Tenâkuz &amp; Aks-i Müstevî</h3>
          <div class="grid2">
            <select id="oi-form"><option>A</option><option>E</option><option>I</option><option>O</option></select>
            <select id="oi-mod"></select>
          </div>
          <div id="oi-out" class="box"></div>
          <div id="oi-sq-svg" style="margin-top:10px;"></div>
        </div>
        <div class="card">
          <h3>Vahdet-i Semâniye (8 Tenâkuz Şartı Hazır Paradokslar)</h3>
          <select id="ov-sel"></select>
          <div id="ov-out" class="box"></div>
        </div>
      </div>
    </section>

    <section id="tab-zabt" class="panel">
      <div class="grid2">
        <div class="card">
          <h3>Zabt Ağacı ve Hasr-ı Aklî</h3>
          <select id="zb-sel"></select>
          <div id="zb-tree" class="box" style="max-height:460px;overflow:auto;"></div>
        </div>
        <div class="card">
          <h3>İnteraktif Tardîd Sihirbazı</h3>
          <button id="zb-rst" style="margin-bottom:8px;">Baştan Başlat</button>
          <div id="zb-wiz" class="box"></div>
        </div>
      </div>
    </section>

    <section id="tab-mods" class="panel">
      <div class="card">
        <h3>15 Temel Müveccehe (8 Basîte + 7 Mürekkebe)</h3>
        <div id="mods-tbl"></div>
      </div>
    </section>

    <section id="tab-cases" class="panel">
      <div class="card">
        <h3>50 Klasik Kelâm, Felsefe, Sahâif &amp; Risâleler Vakaları</h3>
        <input id="case-q" type="text" placeholder="Vaka ara (Nesefî, Semerkandî, Cürcânî, Kant, Kripke)..." style="margin-bottom:10px;" />
        <div id="cases-list"></div>
      </div>
    </section>

    <section id="tab-umur" class="panel">
      <div class="card">
        <h3>Umûr-ı Âmme: Mezhebler, Deliller, İtirazlar ve Modern Karşılığı</h3>
        <select id="um-sel"></select>
        <div id="um-out"></div>
      </div>
    </section>

    <section id="tab-mugalata" class="panel">
      <div class="grid2">
        <div class="card">
          <h3>14 Klasik Mugâlata / Safsata Kataloğu</h3>
          <div id="mug-list"></div>
        </div>
        <div class="card">
          <h3>37 Terimli Aranabilir Mantık Sözlüğü</h3>
          <input id="gl-q" type="text" placeholder="Terim ara (tenakuz, zabt, takrib, vahdet)..." style="margin-bottom:8px;" />
          <div id="gl-list" style="max-height:520px;overflow:auto;"></div>
        </div>
      </div>
    </section>

    <section id="tab-dawr" class="panel">
      <div class="grid2">
        <div class="card">
          <h3>Semerkandî (es-Sahâif) Devr &amp; Teselsül Denetçisi</h3>
          <p class="sub">Her satıra <code>Sebep -> Sonuç</code> yazın (ör. <code>A -> B</code>):</p>
          <textarea id="dawr-in" rows="5">A -> B
B -> C
C -> A</textarea>
          <label style="display:block;margin:8px 0;"><input type="checkbox" id="dawr-inf" style="width:auto;" /> Sonsuz zincir (Teselsül) varsay</label>
          <button class="primary" id="dawr-run">Devr / Teselsül Denetle</button>
          <div id="dawr-out" class="box"></div>
        </div>
        <div class="card">
          <h3>Sahâifü'l-İlâhiyye Umûr-ı Âmme (6 Sahîfe)</h3>
          <div id="sah-tax"></div>
        </div>
      </div>
    </section>
  </main>

  <script id="db" type="application/json">{embedded_json}</script>
  <script>
    const DB = JSON.parse(document.getElementById('db').textContent);
    document.querySelectorAll('#nav-tabs button').forEach(b => b.addEventListener('click', () => {{
      document.querySelectorAll('#nav-tabs button').forEach(x => x.classList.remove('active'));
      document.querySelectorAll('.panel').forEach(x => x.classList.remove('active'));
      b.classList.add('active');
      document.getElementById('tab-' + b.dataset.tab).classList.add('active');
    }}));

    // 1. Offline 14,400 Qiyas + Heatmap
    const Q = DB.qiyas_14400;
    const FMAP = {{ A: 0, E: 1, I: 2, O: 3 }};
    const coreOpts = Q.core_ids.map((id, i) => {{
      const m = Q.all_mods.find(x => x.id === id);
      return `<option value="${{i}}">${{m.code}} — ${{m.tr}}</option>`;
    }}).join('');
    document.getElementById('oq-mm').innerHTML = coreOpts;
    document.getElementById('oq-mjm').innerHTML = coreOpts;
    document.getElementById('oi-mod').innerHTML = Q.core_ids.map(id => {{
      const m = Q.all_mods.find(x => x.id === id);
      return `<option value="${{id}}">${{m.code}} — ${{m.tr}}</option>`;
    }}).join('');

    const fmtTr = (s, p, f, m) => ({{
      A: `Her ${{s}}, ${{p}}'dir [${{m.tr}}]`,
      E: `Hiçbir ${{s}}, ${{p}} değildir [${{m.tr}}]`,
      I: `Bazı ${{s}}, ${{p}}'dir [${{m.tr}}]`,
      O: `Bazı ${{s}}, ${{p}} değildir [${{m.tr}}]`,
    }}[f]);

    const getToken = (idx, sc) => {{
      if (sc === 'qudama' && Q.qudama_delta && Q.qudama_delta[idx]) return Q.qudama_delta[idx];
      if (sc === 'farabi_imkan' && Q.farabi_delta && Q.farabi_delta[idx]) return Q.farabi_delta[idx];
      return Q.tokens[idx];
    }};

    const fmtTokBrief = (tok) => {{
      if (tok.startsWith('P')) {{
        const cm = Q.all_mods[parseInt(tok.slice(2), 10)];
        return `MÜNTİC (${{tok[1]}}:${{cm.code}})`;
      }}
      return `AKÎM (${{Q.fallacies[parseInt(tok.slice(1), 10)]}})`;
    }};

    function evalOfflineQiyas() {{
      const school = document.getElementById('oq-school').value;
      const fig = parseInt(document.getElementById('oq-fig').value, 10);
      const S = document.getElementById('oq-s').value || 'S';
      const M = document.getElementById('oq-m').value || 'M';
      const P = document.getElementById('oq-p').value || 'P';
      const mf = document.getElementById('oq-mf').value;
      const mjf = document.getElementById('oq-mjf').value;
      const mmI = parseInt(document.getElementById('oq-mm').value, 10);
      const mjmI = parseInt(document.getElementById('oq-mjm').value, 10);
      const idx = (((fig - 1) * 4 + FMAP[mf]) * 4 + FMAP[mjf]) * 225 + mmI * 15 + mjmI;
      const tok = getToken(idx, school);
      const mm = Q.all_mods.find(x => x.id === Q.core_ids[mmI]);
      const mjm = Q.all_mods.find(x => x.id === Q.core_ids[mjmI]);
      const minS = (fig === 1 || fig === 2) ? S : M, minP = (fig === 1 || fig === 2) ? M : S;
      const majS = (fig === 1 || fig === 3) ? M : P, majP = (fig === 1 || fig === 3) ? P : M;

      let resHtml = `<div><strong>Suğrâ:</strong> ${{fmtTr(minS, minP, mf, mm)}}</div><div><strong>Kübrâ:</strong> ${{fmtTr(majS, majP, mjf, mjm)}}</div>`;
      if (tok.startsWith('P')) {{
        const cf = tok[1], cm = Q.all_mods[parseInt(tok.slice(2), 10)];
        resHtml += `<div style="margin-top:8px;color:var(--green);font-weight:700;">MÜNTİC (Geçerli) → ${{fmtTr(S, P, cf, cm)}}</div>`;
      }} else {{
        resHtml += `<div style="margin-top:8px;color:var(--red);font-weight:700;">AKÎM (Geçersiz) — Fesâd: ${{Q.fallacies[parseInt(tok.slice(1), 10)]}}</div>`;
      }}
      resHtml += `<div style="margin-top:6px;font-size:0.82rem;color:var(--muted);">3 Mezheb Özeti: <strong>Şemsiyye:</strong> ${{fmtTokBrief(getToken(idx, 'shamsiyya_gelenbevi'))}} · <strong>Kudemâ:</strong> ${{fmtTokBrief(getToken(idx, 'qudama'))}} · <strong>Fârâbî:</strong> ${{fmtTokBrief(getToken(idx, 'farabi_imkan'))}}</div>`;
      document.getElementById('oq-out').innerHTML = resHtml;

      // Offline 3-Circle Venn SVG
      const elim = new Set();
      const wit = [];
      const markUniv = (bitIdx, wantVal, otherIdx, otherVal) => {{
        for (const s of [0,1]) for (const m of [0,1]) for (const p of [0,1]) {{
          const arr = [s,m,p];
          if (arr[bitIdx] === wantVal && arr[otherIdx] === otherVal) elim.add(`${{s}}${{m}}${{p}}`);
        }}
      }};
      const applyPrem = (form, si, pi) => {{
        if (form === 'A') markUniv(si, 1, pi, 0);
        else if (form === 'E') markUniv(si, 1, pi, 1);
        else if (form === 'I') wit.push([si, 1, pi, 1]);
        else if (form === 'O') wit.push([si, 1, pi, 0]);
      }};
      const msI = (fig === 1 || fig === 2) ? 0 : 1, mpI = (fig === 1 || fig === 2) ? 1 : 0;
      const mjsI = (fig === 1 || fig === 3) ? 1 : 2, mjpI = (fig === 1 || fig === 3) ? 2 : 1;
      applyPrem(mf, msI, mpI);
      applyPrem(mjf, mjsI, mjpI);
      const octPos = {{'100':[115,152],'010':[170,74],'001':[225,152],'110':[135,108],'011':[205,108],'101':[170,174],'111':[170,130]}};
      const shadeSvg = [...elim].filter(k => octPos[k]).map(k => `<circle cx="${{octPos[k][0]}}" cy="${{octPos[k][1]}}" r="15" fill="rgba(231,76,60,0.45)" />`).join('');
      const witSvg = wit.map(([a,av,b,bv]) => {{
        const cands = Object.keys(octPos).filter(k => !elim.has(k) && +k[a]===av && +k[b]===bv);
        return cands.slice(0,1).map(k => `<text x="${{octPos[k][0]}}" y="${{octPos[k][1]+5}}" text-anchor="middle" fill="#2ecc71" font-size="16" font-weight="800">×</text>`).join('');
      }}).join('');
      document.getElementById('oq-venn').innerHTML = `
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 218" style="width:100%;max-width:340px;background:#0d141d;border-radius:10px;border:1px solid #2b3a4b;">
          ${{shadeSvg}}
          <circle cx="170" cy="84" r="56" fill="rgba(93,173,226,0.08)" stroke="#5dade2" stroke-width="2" />
          <circle cx="132" cy="144" r="56" fill="rgba(212,168,83,0.08)" stroke="#d4a853" stroke-width="2" />
          <circle cx="208" cy="144" r="56" fill="rgba(46,204,113,0.08)" stroke="#2ecc71" stroke-width="2" />
          ${{witSvg}}
          <text x="170" y="20" text-anchor="middle" fill="#5dade2" font-size="11" font-weight="700">M: ${{M}}</text>
          <text x="72" y="206" text-anchor="middle" fill="#d4a853" font-size="11" font-weight="700">S: ${{S}}</text>
          <text x="268" y="206" text-anchor="middle" fill="#2ecc71" font-size="11" font-weight="700">P: ${{P}}</text>
        </svg>`;

      let hm = `<div class="hc">S\\K</div>` + Q.core_ids.map((_, j) => `<div class="hc">${{Q.all_mods.find(x=>x.id===Q.core_ids[j]).code}}</div>`).join('');
      for (let i = 0; i < 15; i++) {{
        const rm = Q.all_mods.find(x => x.id === Q.core_ids[i]);
        hm += `<div class="hc">${{rm.code}}</div>`;
        for (let j = 0; j < 15; j++) {{
          const ci = (((fig - 1) * 4 + FMAP[mf]) * 4 + FMAP[mjf]) * 225 + i * 15 + j;
          const t = getToken(ci, school);
          if (t.startsWith('P')) {{
            const cf = t[1], cm = Q.all_mods[parseInt(t.slice(2), 10)];
            hm += `<div class="hc hp" data-r="${{i}}" data-c="${{j}}">${{cf}}:${{cm.code}}</div>`;
          }} else {{
            hm += `<div class="hc hs" data-r="${{i}}" data-c="${{j}}">×</div>`;
          }}
        }}
      }}
      const hmEl = document.getElementById('oq-hm');
      hmEl.innerHTML = hm;
      hmEl.querySelectorAll('.hc[data-r]').forEach(el => el.addEventListener('click', () => {{
        document.getElementById('oq-mm').value = el.dataset.r;
        document.getElementById('oq-mjm').value = el.dataset.c;
        evalOfflineQiyas();
      }}));
    }}
    ['oq-school','oq-fig','oq-s','oq-m','oq-p','oq-mf','oq-mjf','oq-mm','oq-mjm'].forEach(id => {{
      document.getElementById(id).addEventListener('change', evalOfflineQiyas);
      document.getElementById(id).addEventListener('input', evalOfflineQiyas);
    }});
    evalOfflineQiyas();

    // Theme toggle (Dark / Parchment Yazma)
    const themeBtn = document.getElementById('theme-btn');
    if (themeBtn) {{
      themeBtn.addEventListener('click', () => {{
        document.body.classList.toggle('light');
        themeBtn.textContent = document.body.classList.contains('light') ? '🌙 Gece' : '📜 Yazma';
      }});
    }}

    // Offline Tahlil-i Qiyas (reverse search over embedded 43,200 verdicts)
    const otMod = document.getElementById('ot-mod');
    if (otMod) otMod.innerHTML = Q.core_ids.map(id => {{
      const m = Q.all_mods.find(x => x.id === id);
      return `<option value="${{id}}">${{m.code}} — ${{m.tr}}</option>`;
    }}).join('');
    document.getElementById('ot-btn')?.addEventListener('click', () => {{
      const school = document.getElementById('oq-school').value;
      const tf = document.getElementById('ot-f').value;
      const tmod = document.getElementById('ot-mod').value;
      const forms = ['A','E','I','O'];
      const hits = [];
      for (let f = 1; f <= 4; f++) for (let mfI = 0; mfI < 4; mfI++) for (let mjfI = 0; mjfI < 4; mjfI++) {{
        for (let i = 0; i < 15; i++) for (let j = 0; j < 15; j++) {{
          const ci = (((f - 1) * 4 + mfI) * 4 + mjfI) * 225 + i * 15 + j;
          const t = getToken(ci, school);
          if (t.startsWith('P') && t[1] === tf) {{
            const cm = Q.all_mods[parseInt(t.slice(2), 10)];
            if (cm.id === tmod) hits.push({{ f, mf: forms[mfI], mjf: forms[mjfI], mm: i, mjm: j }});
          }}
        }}
      }}
      const out = document.getElementById('ot-out');
      if (!hits.length) {{ out.innerHTML = 'Bu hedef için birebir cihetli kıyâs bulunamadı.'; return; }}
      out.innerHTML = `<strong>${{hits.length}}</strong> birebir eşleşme bulundu (ilk 8): ` + hits.slice(0, 8).map(h =>
        `<button class="ot-pick" data-f="${{h.f}}" data-mf="${{h.mf}}" data-mjf="${{h.mjf}}" data-mm="${{h.mm}}" data-mjm="${{h.mjm}}" style="margin:3px;">Ş${{h.f}} (${{h.mf}}:${{Q.all_mods.find(x=>x.id===Q.core_ids[h.mm]).code}} + ${{h.mjf}}:${{Q.all_mods.find(x=>x.id===Q.core_ids[h.mjm]).code}})</button>`
      ).join('');
      out.querySelectorAll('.ot-pick').forEach(b => b.addEventListener('click', () => {{
        document.getElementById('oq-fig').value = b.dataset.f;
        document.getElementById('oq-mf').value = b.dataset.mf;
        document.getElementById('oq-mjf').value = b.dataset.mjf;
        document.getElementById('oq-mm').value = b.dataset.mm;
        document.getElementById('oq-mjm').value = b.dataset.mjm;
        evalOfflineQiyas();
      }}));
    }});

    // 2. Immediate + Vahdet
    function renderImm() {{
      const modId = document.getElementById('oi-mod').value;
      const k = document.getElementById('oi-form').value + ':' + modId;
      const d = DB.immediate_60[k];
      document.getElementById('oi-out').innerHTML = `
        <div><strong>Kaziyye:</strong> ${{d.prop_tr}}</div><div class="ar">${{d.prop_ar}}</div>
        <div style="margin-top:6px;"><strong>Tenâkuz:</strong> ${{d.tan_tr}}</div><div class="ar">${{d.tan_ar}}</div>
        <div style="margin-top:6px;"><strong>Aks-i Müstevî:</strong> ${{d.aks_tr}}</div><div class="ar">${{d.aks_ar}}</div>`;

      const m = Q.all_mods.find(x => x.id === modId) || {{ code: modId, tr: modId }};
      const dA = DB.immediate_60['A:' + modId], dE = DB.immediate_60['E:' + modId];
      const dI = DB.immediate_60['I:' + modId], dO = DB.immediate_60['O:' + modId];
      const isMum = modId.indexOf('mumkina') !== -1;
      const box = (x, y, col, f, row) => `
        <rect x="${{x}}" y="${{y}}" width="160" height="58" rx="8" fill="#131c26" stroke="${{col}}" stroke-width="1.6"/>
        <text x="${{x+10}}" y="${{y+18}}" fill="${{col}}" font-size="11.5" font-weight="700">${{f}} · ${{m.code}}</text>
        <text x="${{x+150}}" y="${{y+18}}" text-anchor="end" fill="${{row.aks_ok ? '#2ecc71' : '#e74c3c'}}" font-size="9.5" font-weight="700">${{row.aks_ok ? 'Aks ✓' : 'Aks ×'}}</text>
        <text x="${{x+80}}" y="${{y+42}}" text-anchor="middle" fill="#cbd5e1" font-size="9">${{row.aks_ok ? 'Mün‘akis' : 'Dönüşmez'}}</text>`;
      document.getElementById('oi-sq-svg').innerHTML = `
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 225" style="width:100%;max-width:520px;background:#0c131c;border-radius:10px;border:1px solid #2b3a4b;">
          <line x1="190" y1="54" x2="270" y2="54" stroke="#e74c3c" stroke-width="1.6" ${{isMum ? 'stroke-dasharray="4,3"' : ''}}/>
          <line x1="190" y1="168" x2="270" y2="168" stroke="#5dade2" stroke-width="1.6" stroke-dasharray="4,3"/>
          <line x1="110" y1="83" x2="110" y2="139" stroke="#2ecc71" stroke-width="1.6"/>
          <line x1="350" y1="83" x2="350" y2="139" stroke="#f39c12" stroke-width="1.6"/>
          <line x1="190" y1="80" x2="270" y2="142" stroke="#d4a853" stroke-width="1.8"/>
          <line x1="270" y1="80" x2="190" y2="142" stroke="#d4a853" stroke-width="1.8"/>
          <text x="230" y="18" text-anchor="middle" fill="#d4a853" font-size="11" font-weight="700">Muvâzehât &amp; Aks Karesi — ${{m.tr}}</text>
          <text x="230" y="47" text-anchor="middle" fill="#f87171" font-size="8.5">${{isMum ? 'Lâ-Tezâdd' : 'Tezâdd'}}</text>
          <text x="230" y="114" text-anchor="middle" fill="#d4a853" font-size="8.5" font-weight="700">Tenâkuz</text>
          <text x="230" y="182" text-anchor="middle" fill="#7dd3fc" font-size="8.5">Duhûl Tahte't-Tezâdd</text>
          ${{box(30, 25, '#2ecc71', 'A', dA)}}
          ${{box(270, 25, '#e74c3c', 'E', dE)}}
          ${{box(30, 139, '#5dade2', 'I', dI)}}
          ${{box(270, 139, '#f39c12', 'O', dO)}}
        </svg>`;
    }}
    document.getElementById('oi-form').addEventListener('change', renderImm);
    document.getElementById('oi-mod').addEventListener('change', renderImm);
    renderImm();

    const ovSel = document.getElementById('ov-sel');
    ovSel.innerHTML = DB.vahdet_presets.map(p => `<option value="${{p.id}}">${{p.title_tr}}</option>`).join('');
    function renderVahdet() {{
      const p = DB.vahdet_presets.find(x => x.id === ovSel.value) || DB.vahdet_presets[0];
      const keys = ['subject','predicate','time','place','potency_act','whole_part','condition','relation'];
      const diffs = keys.filter(k => String(p.p1[k]).toLowerCase() !== String(p.p2[k]).toLowerCase());
      document.getElementById('ov-out').innerHTML = `
        <div>1) ${{p.p1.text_tr}}</div><div>2) ${{p.p2.text_tr}}</div>
        <div style="margin-top:6px;font-weight:700;color:${{diffs.length?'var(--red)':'var(--green)'}};">
          ${{diffs.length ? 'SAHTE ÇELİŞKİ — İhlâl Edilen Vahdet(ler): ' + diffs.join(', ') : 'HAKÎKÎ TENÂKUZ (8/8 Vahdet Tam)'}}
        </div>`;
    }}
    ovSel.addEventListener('change', renderVahdet);
    renderVahdet();

    // 3. Zabt
    const zbSel = document.getElementById('zb-sel');
    zbSel.innerHTML = DB.zabt_trees.map(t => `<option value="${{t.id}}">${{t.title_tr}} (${{t.expected_leaves}})</option>`).join('');
    let wizPath = [];
    function renderZabt() {{
      const t = DB.zabt_trees.find(x => x.id === zbSel.value) || DB.zabt_trees[0];
      const rec = n => n.is_leaf
        ? `<li><span class="badge">${{n.leaf_code}}</span> <strong>${{n.label_tr}}</strong> — <span class="sub">${{n.example_tr}}</span></li>`
        : `<li><strong>${{n.label_tr}}</strong><div class="sub">${{n.question_tr || ''}}</div><ul>${{n.children.map(rec).join('')}}</ul></li>`;
      document.getElementById('zb-tree').innerHTML = `<ul>${{rec(t.root)}}</ul>`;
      let cur = t.root;
      for (const sid of wizPath) cur = (cur.children || []).find(c => c.id === sid) || cur;
      const box = document.getElementById('zb-wiz');
      if (cur.is_leaf) {{
        box.innerHTML = `<div class="badge">${{cur.leaf_code}}</div> <strong>${{cur.label_tr}}</strong><div class="ar">${{cur.label_ar}}</div><div>${{cur.leaf_desc_tr}}</div>`;
      }} else {{
        box.innerHTML = `<div><strong>${{cur.question_tr}}</strong></div><div class="ar">${{cur.question_ar}}</div>` +
          cur.children.map(c => `<button class="zopt" data-id="${{c.id}}" style="display:block;width:100%;text-align:left;margin-top:6px;">${{c.label_tr}}</button>`).join('');
        box.querySelectorAll('.zopt').forEach(btn => btn.addEventListener('click', () => {{ wizPath.push(btn.dataset.id); renderZabt(); }}));
      }}
    }}
    zbSel.addEventListener('change', () => {{ wizPath = []; renderZabt(); }});
    document.getElementById('zb-rst').addEventListener('click', () => {{ wizPath = []; renderZabt(); }});
    renderZabt();

    // 4. Modalities
    document.getElementById('mods-tbl').innerHTML = `<table><thead><tr><th>Kod</th><th>Türkçe</th><th>Arapça</th><th>Nev‘</th><th>Tânım</th></tr></thead><tbody>` +
      DB.modalities.map(m => `<tr><td><code>${{m.code}}</code></td><td>${{m.tr}}</td><td class="ar">${{m.ar}}</td><td>${{m.kind}}</td><td>${{m.definition_tr}}</td></tr>`).join('') + `</tbody></table>`;

    // 5. 50 Cases
    // Umûr-ı âmme
    const hx = (v) => String(v ?? '').replace(/[&<>"]/g, c => ({{ '&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;' }}[c]));
    const umSrc = (s) => !s ? '' : `<div class="box"><span class="badge">${{hx(s.label.tr)}}</span> ` + (s.quote
      ? `${{hx(s.quote.book_title)}}, s. ${{hx(s.quote.page)}}<div class="ar">${{hx(s.quote.text)}}</div>${{hx(s.quote.tr)}}` : hx(s.ref)) + '</div>';
    function renderUmur() {{
      const q = DB.umur[Number(document.getElementById('um-sel').value) || 0];
      document.getElementById('um-out').innerHTML = `<div class="ar">${{hx(q.title.ar)}}</div>`
        + '<h4>Mezhebler</h4>' + q.positions.map(p => `<div class="box"><strong>${{hx(p.name.tr)}}</strong> — ${{hx(p.holders)}}${{umSrc(p.source)}}</div>`).join('')
        + '<h4>Deliller</h4>' + q.arguments.map(a => `<div class="box">${{hx(a.sentences.tr.minor)}}<br>${{hx(a.sentences.tr.major)}}<br><strong>∴ ${{hx(a.sentences.tr.conclusion)}}</strong>${{a.note ? `<div class="sub">${{hx(a.note.tr)}}</div>` : ''}}${{umSrc(a.source)}}</div>`).join('')
        + '<h4>İtirazlar</h4>' + q.objections.map(o => `<div class="box">${{hx(o.text.tr)}}${{umSrc(o.source)}}${{o.reply ? `<div><strong>Cevap:</strong> ${{hx(o.reply.tr)}}</div>${{umSrc(o.reply_source)}}` : ''}}</div>`).join('')
        + `<h4>Modern karşılığı</h4><div class="box"><span class="badge">${{hx(q.modern.source.label.tr)}}</span> ${{hx(q.modern.counterpart.tr)}}<p><strong>Mukayesenin sınırı:</strong> ${{hx(q.modern.breaks.tr)}}</p></div>`
        + `<p class="sub">${{hx(DB.umur_note.tr)}}</p>`;
    }}
    document.getElementById('um-sel').innerHTML = DB.umur.map((q, i) => `<option value="${{i}}">${{hx(q.chapter.title.tr)}} — ${{hx(q.title.tr)}}</option>`).join('');
    document.getElementById('um-sel').addEventListener('change', renderUmur);
    renderUmur();

    function renderCases() {{
      const q = (document.getElementById('case-q').value || '').toLowerCase();
      const rows = DB.cases.filter(c => !q || JSON.stringify(c).toLowerCase().includes(q));
      document.getElementById('cases-list').innerHTML = rows.map(c => `
        <div class="box">
          <strong>${{c.title.tr}}</strong> <span class="badge">Şekl ${{c.figure}} · ${{c.minor_form}}:${{c.minor_modality}} + ${{c.major_form}}:${{c.major_modality}}</span>
          <div class="ar">${{c.title.ar}}</div>
          <div class="sub">${{c.context.tr}}</div>
        </div>`).join('');
    }}
    document.getElementById('case-q').addEventListener('input', renderCases);
    renderCases();

    // 6. Mugalata & Glossary
    document.getElementById('mug-list').innerHTML = DB.mugalata.map(x => `
      <div class="box"><strong>[${{x.code}}] ${{x.tr}}</strong><div class="ar">${{x.ar}}</div><div class="sub">${{x.desc_tr}}</div></div>`).join('');
    function renderGl() {{
      const q = (document.getElementById('gl-q').value || '').toLowerCase();
      const rows = DB.glossary.filter(g => !q || (g.tr + g.en + g.definition_tr + g.id).toLowerCase().includes(q));
      document.getElementById('gl-list').innerHTML = rows.map(g => `
        <div class="box"><strong>${{g.tr}}</strong> <span class="badge">${{g.category}}</span><div class="ar">${{g.ar}}</div><div class="sub">${{g.definition_tr}}</div></div>`).join('');
    }}
    document.getElementById('gl-q').addEventListener('input', renderGl);
    renderGl();

    // 7. Dawr / Tasalsul JS Checker
    document.getElementById('sah-tax').innerHTML = DB.sahaif_taxonomy.map(s => `<div class="box"><strong>${{s.tr}}</strong> (s. ${{s.pages}})<div class="ar">${{s.ar}}</div></div>`).join('');
    document.getElementById('dawr-run').addEventListener('click', () => {{
      const lines = document.getElementById('dawr-in').value.split(/\\r?\\n/).map(s => s.trim()).filter(Boolean);
      const adj = {{}}; const nodes = new Set();
      for (const ln of lines) {{
        const pts = ln.split(/->|→/).map(s => s.trim());
        if (pts.length === 2) {{ nodes.add(pts[0]); nodes.add(pts[1]); (adj[pts[0]] = adj[pts[0]] || []).push(pts[1]); }}
      }}
      const col = {{}}, st = [], cyc = [];
      const dfs = u => {{
        col[u] = 1; st.push(u);
        for (const v of (adj[u] || [])) {{
          if (col[v] === 1) cyc.push(st.slice(st.indexOf(v)).concat([v]));
          else if (!col[v]) dfs(v);
        }}
        st.pop(); col[u] = 2;
      }};
      [...nodes].forEach(n => {{ if (!col[n]) dfs(n); }});
      const inf = document.getElementById('dawr-inf').checked;
      let msg = [];
      if (cyc.length) msg.push((cyc[0].length <= 3 ? 'DEVR-İ MUSARRAH' : 'DEVR-İ MUZMAR') + ': ' + cyc[0].join(' → '));
      if (inf) msg.push('TESELSÜL: Burhân-ı Tatbîk ve Burhân-ı Esedd ile bâtıldır (Sahâif s. 141).');
      document.getElementById('dawr-out').innerHTML = msg.length
        ? `<strong style="color:var(--red);">HÜKÜM: BÂTIL</strong><br>` + msg.join('<br>')
        : `<strong style="color:var(--green);">HÜKÜM: SÂLİM (Döngü ve teselsül yok)</strong>`;
    }});
  </script>
</body>
</html>"""

        target.write_text(html, encoding="utf-8")
        return target

    def build_compendium_file(self, out_path: Path | None = None) -> Path:
        target = Path(out_path) if out_path else (self.project_root / "dist" / f"Muwajjahat_Kulliyati_v{PACKAGE_VERSION}.md")
        target.parent.mkdir(parents=True, exist_ok=True)
        export_full_compendium_markdown(target)
        return target

    def build_all(self, out_dir: Path | None = None) -> dict[str, Any]:
        dest = Path(out_dir) if out_dir else (self.project_root / "dist")
        dest.mkdir(parents=True, exist_ok=True)
        zip_path = self.build_portable_zip(dest / f"Muwajjahat-Machine-v{PACKAGE_VERSION}-Portable.zip")
        html_path = self.build_offline_html(dest / f"Muwajjahat_Offline_Machine_v{PACKAGE_VERSION}.html")
        comp_path = self.build_compendium_file(dest / f"Muwajjahat_Kulliyati_v{PACKAGE_VERSION}.md")
        return {
            "version": PACKAGE_VERSION,
            "dist_dir": str(dest),
            "artifacts": [
                {"kind": "portable_zip", "name": zip_path.name, "path": str(zip_path), "size_bytes": zip_path.stat().st_size},
                {"kind": "offline_html", "name": html_path.name, "path": str(html_path), "size_bytes": html_path.stat().st_size},
                {"kind": "compendium_md", "name": comp_path.name, "path": str(comp_path), "size_bytes": comp_path.stat().st_size},
            ],
        }
