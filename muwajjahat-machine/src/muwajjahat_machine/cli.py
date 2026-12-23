"""Rich interactive CLI & REPL for the Muwajjahāt / Müveccehât Machine."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

from rich.console import Console
from rich.markup import escape
from rich.panel import Panel
from rich.table import Table
from rich.tree import Tree

from .analytics import run_exhaustive_sweep, run_school_comparison
from .art_studio import (
    AvicennianCountermodelArtist,
    MLAnalyticsArtist,
    ModalOppositionPolygonArtist,
    ProofTreeArtist,
)
from .chain_prover import QiyasMurakkabProver, get_chain_presets
from .classical_mantiq import (
    DalalaAndOppositionsEngine,
    ExistenceReading,
    IftiradProver,
    MadulaEngine,
    MadulaProposition,
    ShartiAlgebraEngine,
    TamthilIstiqraEngine,
    TermStatus,
)
from .corpus import SourceCorpus
from .epistemology import BurhanAnalyzer, CausalRole, EpistemicMatter
from .exporter import (
    export_full_compendium_markdown,
    export_heatmap_latex,
    export_syllogism_html_dossier,
    export_syllogism_latex,
    export_syllogism_markdown,
)
from . import meaning_search, study
from .immediate import ImmediateInferenceEngine
from .independent_audit import SCHOOL_READING, load_audit, prove_mood, save_audit
from .universal_proof import smtlib
from .kalam_critique import CASE_CATEGORIES, CLASSICAL_CASES, DeepMuwajjahatCritic
from .lawahiq import (
    ENTHYMEME_PRESETS,
    TAMTHIL_PRESETS,
    HasriyyaExclusiveEngine,
    MudmarEnthymemeEngine,
    TamthilUsuliEngine,
)
from .ml_engine import explain_syllogism_ml_path, extract_ml_qanuns, train_and_analyze
from .modalities import ALL_CORE_MODALITY_IDS, MODALITIES
from .modern_bridge import ModernModalBridge
from .mugalata import MugalataDetector, search_glossary
from .munazara import MunazaraEngine
from .packager import MachinePackager
from .zabt import ZabtVecihleriEngine
from .parser import ArgumentParser
from .propositions import Form, Proposition
from .proof_engines import KhulfProver
from .reduction import FigureReductionEngine, compare_syllogism_across_schools
from .sahaif_and_risaleler import (
    CurcaniMunazaraAndNisabEngine,
    DawrTasalsulEngine,
    SahaifOntologyEngine,
)
from .semantics import SemanticModelChecker, VectorizedSemanticAuditor
from .shartiyyat import (
    ConditionalProposition,
    ConditionalRelation,
    DisjunctionType,
    DisjunctiveHypothetical,
    IqtiraniShartiEngine,
    ShartiyyatImmediateEngine,
)
from .treatise import TREATISE_PRESETS, TreatiseAuditor
from .umur_amme import get_question, list_questions
from . import shamela_live, witnesses
from .vahdet_and_tahlil import TahlilEngine, VahdetiSemaniyeEngine
from .syllogism import Figure, LogicSchool, QiyasEngine, Syllogism
from .tasavvurat import ConceptTerm, TasavvuratEngine
from .terminology import FIGURES


def _ensure_utf8() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass
    if hasattr(sys.stderr, "reconfigure"):
        try:
            sys.stderr.reconfigure(encoding="utf-8")
        except Exception:
            pass


def _make_syl(figure: int, mf_s: str, mm_s: str, mjf_s: str, mjm_s: str) -> Syllogism:
    fig = Figure(figure)
    mf = Form(mf_s.upper())
    mjf = Form(mjf_s.upper())
    if fig == Figure.FIRST:
        minor, major = Proposition.make("S", "M", mf, mm_s), Proposition.make("M", "P", mjf, mjm_s)
    elif fig == Figure.SECOND:
        minor, major = Proposition.make("S", "M", mf, mm_s), Proposition.make("P", "M", mjf, mjm_s)
    elif fig == Figure.THIRD:
        minor, major = Proposition.make("M", "S", mf, mm_s), Proposition.make("M", "P", mjf, mjm_s)
    else:
        minor, major = Proposition.make("M", "S", mf, mm_s), Proposition.make("P", "M", mjf, mjm_s)
    return Syllogism(fig, minor, major)


def _cmd_evaluate(args: argparse.Namespace, console: Console) -> int:
    syl = _make_syl(args.figure, args.minor_form, args.minor_mod, args.major_form, args.major_mod)
    school = LogicSchool(getattr(args, "school", LogicSchool.SHAMSIYYA_GELENBEVI.value))
    engine = QiyasEngine(school=school)
    res = engine.evaluate(syl)

    lang = getattr(args, "lang", "all")
    status = "[bold green]Müntic (PRODUCTIVE)[/]" if (lang == "tr" and res.is_productive) else (
        "[bold red]Akîm (STERILE)[/]" if lang == "tr" else (
            "[bold green]PRODUCTIVE / مُنتِج / Müntic[/]" if res.is_productive else "[bold red]STERILE / عقيم / Akîm[/]"
        )
    )
    if lang == "tr":
        body = [
            f"Mezheb: {school.value}",
            f"Şekl: {FIGURES[syl.figure.value].tr}",
            f"Darb: {res.mood_name}",
            f"Suğrâ (Küçük Öncül): {syl.minor.render('tr')}",
            f"Kübrâ (Büyük Öncül): {syl.major.render('tr')}",
            f"Hüküm: {status}",
        ]
        if res.conclusion:
            body.append(f"Netîce: [bold cyan]{res.conclusion.render('tr')}[/]")
        else:
            body.append(f"İllet-i Ukm: [yellow]{res.fallacy_code}[/]")
            body.append(f"Sebeb: {res.failure_reason_tr}")
        console.print(Panel("\n".join(body), title="Kıyâs Tahlîli"))
    else:
        body = [
            f"School: {school.value}",
            f"Figure: {FIGURES[syl.figure.value].format()}",
            f"Mood: {res.mood_name}",
            f"Minor (الصغرى / Suğrâ): {syl.minor.render('en')} | {syl.minor.render('tr')} | {syl.minor.render('ar')}",
            f"Major (الكبرى / Kübrâ): {syl.major.render('en')} | {syl.major.render('tr')} | {syl.major.render('ar')}",
            f"Verdict: {status}",
        ]
        if res.conclusion:
            body.append(
                f"Conclusion (النتيجة / Netîce): [bold cyan]{res.conclusion.render('en')}[/] | {res.conclusion.render('tr')} | {res.conclusion.render('ar')}"
            )
        else:
            body.append(f"Fallacy Code (علّة العقم): [yellow]{res.fallacy_code}[/]")
            body.append(f"Reason: {res.failure_reason_en} / {res.failure_reason_tr}")
        console.print(Panel("\n".join(body), title="Qiyās Evaluation"))

    if res.proof_steps:
        table = Table(title="Proof Steps (البرهان / İsbât)")
        table.add_column("#", style="cyan")
        table.add_column("Rule")
        table.add_column("English")
        table.add_column("Ottoman/TR")
        table.add_column("Arabic")
        for step in res.proof_steps:
            table.add_row(str(step.step_no), step.rule, step.en, step.tr, step.ar)
        console.print(table)

    if not res.is_productive and getattr(args, "repair", False):
        repairs = engine.suggest_repairs(syl)
        if repairs:
            rt = Table(title="Minimal 1-Edit Repairs (الإصلاح)")
            rt.add_column("Edit")
            rt.add_column("Description")
            rt.add_column("New Conclusion")
            for rep in repairs:
                rt.add_row(rep["edit_target"], rep["description"]["en"], rep["conclusion"]["rendered"]["en"])
            console.print(rt)

    if not res.is_productive and args.counterexample:
        checker = SemanticModelChecker()
        mf, mjf = syl.minor.form, syl.major.form
        target = Proposition.make("S", "P", Form.I if mf.is_particular or mjf.is_particular else Form.A, "mutlaqa_amma")
        if mf.is_negative or mjf.is_negative:
            target = Proposition.make("S", "P", Form.O if mf.is_particular or mjf.is_particular else Form.E, "mutlaqa_amma")
        ce = checker.find_syllogism_counterexample(syl.minor, syl.major, target)
        if ce:
            console.print(Panel(str(ce.as_dict()["model"]), title="Semantic Counterexample (التخلف / Nakz)"))

    if getattr(args, "ml_explain", False):
        ml_path = explain_syllogism_ml_path(
            syl.figure.value, syl.minor.form.value, syl.minor.modality.id, syl.major.form.value, syl.major.modality.id
        )
        mt = Table(title=f"ML DecisionTree Path (Pred={'Productive' if ml_path['ml_predicted_productive'] else 'Sterile'}, P={ml_path['ml_productive_probability']})")
        mt.add_column("Node"); mt.add_column("TR Rule"); mt.add_column("EN Rule")
        for st in ml_path["path_steps"]:
            mt.add_row(str(st["node_id"]), st["rule_tr"], st["rule_en"])
        console.print(mt)
    return 0


def _cmd_immediate(args: argparse.Namespace, console: Console) -> int:
    prop = Proposition.make(args.subject, args.predicate, Form(args.form.upper()), args.mod)
    eng = ImmediateInferenceEngine()

    console.print(Panel(f"EN: {prop.render('en')}\nTR: {prop.render('tr')}\nAR: {prop.render('ar')}", title="Source Proposition"))
    if args.op in ("all", "tanaqud"):
        c = eng.contradict(prop)
        console.print(Panel(
            f"EN: {c.contradictory.render('en')}\nTR: {c.contradictory.render('tr')}\nAR: {c.contradictory.render('ar')}\nRule: {c.rule_en}",
            title="Tanāquḍ (التناقض / Tenâkuz)",
        ))
    if args.op in ("all", "aks_mustawi"):
        a = eng.convert_simple(prop)
        msg = f"Converts: {a.converts}\n"
        if a.converse:
            msg += f"EN: {a.converse.render('en')}\nTR: {a.converse.render('tr')}\nAR: {a.converse.render('ar')}\n"
        msg += f"Rule: {a.rule_en}"
        console.print(Panel(msg, title="ʿAks Mustawī (العكس المستوي / Aks-i Müstevî)"))
    if args.op in ("all", "aks_naqid"):
        n = eng.convert_contraposition(prop, school=args.school)
        msg = f"Converts ({args.school}): {n.converts}\n"
        if n.converse:
            msg += f"EN: {n.converse.render('en')}\nTR: {n.converse.render('tr')}\nAR: {n.converse.render('ar')}\n"
        msg += f"Rule: {n.rule_en}"
        console.print(Panel(msg, title=f"ʿAks al-Naqīḍ ({args.school})"))
    return 0


def _cmd_sweep(console: Console) -> int:
    console.print("[cyan]Running exhaustive 14,400-mood Qiyās sweep...[/]")
    summary = run_exhaustive_sweep()
    table = Table(title=f"14,400-Mood Sweep Summary (Productive: {summary['total_productive']} / {summary['total_syllogisms']})")
    table.add_column("Figure")
    table.add_column("Total", justify="right")
    table.add_column("Productive", justify="right")
    table.add_column("Rate", justify="right")
    for fig_id, stats in summary["by_figure"].items():
        table.add_row(f"Figure {fig_id}", str(stats["total"]), str(stats["productive"]), f"{stats['rate']*100:.2f}%")
    console.print(table)
    return 0


def _cmd_schools(console: Console) -> int:
    console.print("[cyan]Running 3-School 14,400-mood comparison...[/]")
    rep = run_school_comparison()
    table = Table(title="Cross-School Productivity Comparison (14,400 Moods per School)")
    table.add_column("School")
    table.add_column("Total Productive", justify="right")
    table.add_column("Rate", justify="right")
    table.add_column("Fig 1", justify="right")
    table.add_column("Fig 2", justify="right")
    table.add_column("Fig 3", justify="right")
    table.add_column("Fig 4", justify="right")
    for sname, sdata in rep["schools"].items():
        bf = sdata["by_figure"]
        table.add_row(
            sname, str(sdata["total_productive"]), f"{sdata['rate']*100:.2f}%",
            str(bf["1"]), str(bf["2"]), str(bf["3"]), str(bf["4"]),
        )
    console.print(table)
    return 0


def _cmd_ml(console: Console) -> int:
    console.print("[cyan]Training Decision Trees, Random Forests, Neural MLP, Fallacy Classifier & Embeddings...[/]")
    rep = train_and_analyze()
    gp = rep["global_productivity"]
    fc = rep["fallacy_classification"]
    emb = rep["modality_embeddings"]
    bm = rep.get("model_benchmark", {})
    console.print(Panel(
        f"Decision Tree Test Accuracy:   {gp['decision_tree_test_accuracy']*100:.2f}%\n"
        f"Random Forest Test Accuracy:   {gp['random_forest_test_accuracy']*100:.2f}%\n"
        f"Neural MLP Test Accuracy:      {gp.get('neural_mlp_test_accuracy', 0)*100:.2f}%\n"
        f"Random Forest 5-Fold CV:       {gp['random_forest_5fold_cv_accuracy']*100:.2f}%\n"
        f"Conclusion Modality RF/MLP:    {rep['conclusion_modality_prediction']['test_accuracy']*100:.2f}% / "
        f"{rep['conclusion_modality_prediction'].get('neural_mlp_test_accuracy', 0)*100:.2f}%\n"
        f"Fallacy Classifier RF/MLP:     {fc['random_forest_test_accuracy']*100:.2f}% / "
        f"{fc.get('neural_mlp_test_accuracy', 0)*100:.2f}%\n"
        f"Modality PCA Explained Var:    {emb['pca_explained_variance_ratio']}",
        title="ML Rule-Discovery, Neural MLP Benchmark & Embeddings",
    ))
    if "unseen_modality_test" in rep:
        u = rep["unseen_modality_test"]
        console.print(f"[yellow]{rep['caveat']['en']}[/]\nMean accuracy on a modality the tree never saw: {u['mean_accuracy']*100:.2f}% "
                      f"(always answering “sterile”: {u['mean_baseline']*100:.2f}%)")
    return 0


def _cmd_umur(args: argparse.Namespace, console: Console) -> int:
    lang = args.lang
    tr = lang == "tr"
    if not args.question:
        for ch in list_questions():
            table = Table(title=f"{ch['title'][lang]} ({ch['title']['ar']}) — {ch['books']}")
            table.add_column("ID", style="cyan"); table.add_column("Mesele" if tr else "Question")
            for q in ch["questions"]:
                table.add_row(q["id"], q["title"][lang])
            console.print(table)
        return 0
    try:
        q = get_question(args.question, args.school)
    except KeyError:
        console.print(f"[red]{'Böyle bir mesele yok' if tr else 'No such question'}: {args.question}[/]")
        return 2

    def src(s: dict) -> str:
        quote = s["quote"]
        where = f"{quote['book_title']}, s. {quote['page']}: {quote['text']}" if quote else s["ref"]
        return f"  [{'green' if s['status'] == 'quoted' else 'yellow'}]({s['label'][lang]})[/] {escape(where)}"

    console.print(Panel("\n".join(f"• {p['name'][lang]} — {p['holders']}\n{src(p['source'])}" for p in q["positions"]),
                        title=f"{q['title'][lang]} ({q['title']['ar']})"))
    for a in q["arguments"]:
        s, r = a["sentences"][lang], a["result"]
        if a["kind"] == "istisnai" and r["productive"]:
            verdict = "Sûreti geçerli (doğruluk tablosu)" if tr else "Valid in form (truth table)"
        else:
            verdict = ("İki denetim de geçerli buluyor" if tr else "Both checks find it valid") if r["productive"] and r["verdict"] == "agree" else r["verdict"]
        console.print(Panel(f"{s['minor']}\n{s['major']}\n[bold]∴ {s['conclusion']}[/]\n\n[green]{verdict}[/]\n{src(a['source'])}\n{a['note'][lang] if a['note'] else ''}",
                            title=f"{'Delil' if tr else 'Argument'}: {a['id']}"))
    for o in q["objections"]:
        reply = f"\n[cyan]{'Cevap' if tr else 'Reply'}:[/] {o['reply'][lang]}" if o["reply"] else ""
        console.print(Panel(f"{o['text'][lang]}\n{src(o['source'])}{reply}", title=f"{'İtiraz' if tr else 'Objection'} → {o['against']} ({o['targets']})"))
    m = q["modern"]
    console.print(Panel(f"{m['counterpart'][lang]}\n\n[yellow]{'Mukayesenin sınırı' if tr else 'Where the comparison breaks down'}:[/] {m['breaks'][lang]}",
                        title=m["source"]["label"][lang]))
    console.print(f"[dim]{q['note'][lang]}[/]")
    return 0


def _cmd_ask(args: argparse.Namespace, console: Console) -> int:
    tr = args.lang == "tr"
    res = meaning_search.search(args.question, args.per_book)
    console.print(f"[dim]{'Bulunan kavramlar' if tr else 'Concepts found'}: {', '.join(c[args.lang] for c in res['concepts']) or '—'}[/]")
    for col in res["main"] + res["others"]:
        if not col["hits"]:
            console.print(f"[yellow]{col['title']}: {'yakın bir yer bulunamadı' if tr else 'nothing close enough'}[/]")
        for h in col["hits"]:
            page = f"s. {h['page']} · " if h["page"] else ""
            body = "\n".join(x for x in (h["title"], h["text"], h[args.lang]) if x)
            console.print(Panel(escape(body), title=f"{col['title']} — {page}{h['status_label'][args.lang]}"))
    for q in res["questions"]:
        console.print(f"→ umur {q['id']}: {q['title'][args.lang]}")
    return 0


def _cmd_study(args: argparse.Namespace, console: Console) -> int:
    tr, lang, history = args.lang == "tr", args.lang, []
    while True:
        q = study.next_question(history, lesson=args.lesson or None)
        if not any(h["skill"] == q["skill"] for h in history):
            console.print(Panel(f"{q['lesson']['text'][lang]}\n[dim]{q['lesson']['books']}[/]", title=q["lesson"]["title"][lang]))
        console.print(f"\n[bold]{escape(q['prompt'][lang])}[/]")
        for g in q["given"]:
            console.print(f"  {escape(g[lang])}")
        for i, o in enumerate(q["options"], 1):
            console.print(f"  {i}. {o['label'][lang]}")
        try:
            raw = console.input("Cevap (q: çık) > " if tr else "Answer (q to quit) > ").strip()
        except EOFError:
            raw = "q"
        if raw.lower() == "q":
            known = study.mastery(history)
            console.print(", ".join(f"{x['title'][lang]}: {known[x['id']]:.0%}" for x in study.LESSONS if any(h["skill"] == x["id"] for h in history)))
            return 0
        if not raw.isdigit() or not 1 <= int(raw) <= len(q["options"]):
            continue
        g = study.grade(q["skill"], q["seed"], q["options"][int(raw) - 1]["id"])
        history.append({"skill": q["skill"], "right": g["right"], "mistake": g["mistake"]})
        if g["right"]:
            console.print(f"[green]{'Doğru' if tr else 'Right'}.[/] {escape(g['why'][lang])}")
        else:
            console.print(f"[red]{g['mistake_text'][lang]}[/]\n{'Doğrusu' if tr else 'Answer'}: [bold]{g['answer_label'][lang]}[/]. {escape(g['why'][lang])}")


def _cmd_witnesses(args: argparse.Namespace, console: Console) -> int:
    lang, tr = args.lang, args.lang == "tr"
    subject = {"actual": "S fiilen S olan" if tr else "S is what is actually S", "possible": "S olması mümkin olan" if tr else "S is what can be S"}
    wasf = {"ma_dama": "vasıf sürdükçe" if tr else "while the description holds", "bi_shart": "vasıf şartıyla" if tr else "on condition of the description"}
    for rule in witnesses.compare():
        console.print(f"\n[bold cyan]{rule['title'][lang]}[/]")
        for p in rule["positions"]:
            q = p["quote"]
            console.print(f"  [bold]{escape(p['holders'][lang])}[/]: {escape(p['result'][lang])}")
            console.print(f"    «{q['text']}»  {q['url']}")
            on = ("her okuyuşta" if tr else "on every reading") if p["holds_everywhere"] else "; ".join(
                f"{subject[h['subject']]}, {wasf[h['wasf']]}" for h in p["holds_on"]) or ("denenen hiçbir okuyuşta" if tr else "on none of the readings tried")
            console.print(f"    {'Aynı netîceyi veren sütunlar' if tr else 'Columns that agree'}: {', '.join(p['agrees']) or '—'}")
            console.print(f"    {'Denetleyiciye göre geçerli' if tr else 'Valid by the checker'}: {on}")
        if rule["note"]:
            console.print(f"  [dim]{escape(rule['note'][lang])}[/]")
    return 0


def _cmd_shamela(args: argparse.Namespace, console: Console) -> int:
    tr = args.lang == "tr"
    phrases = shamela_live.phrases_for(args.question)
    if not phrases:
        console.print("[yellow]" + ("Soruda bilinen bir ıstılah yok; Arapça bir ibâre yazın." if tr else "No known term in the question; type an Arabic phrase.") + "[/]")
        return 1
    console.print(f"[dim]{'mcp.shamela.ws adresine gönderiliyor' if tr else 'Sending to mcp.shamela.ws'}: {' · '.join(phrases)}[/]")
    try:
        res = shamela_live.search(args.question, args.scope, args.limit)
    except shamela_live.ShamelaUnavailable as exc:
        console.print(f"[red]{'Kütüphâneye ulaşılamadı' if tr else 'The library could not be reached'}:[/] {escape(str(exc))}")
        return 1
    if not res["hits"]:
        console.print("Bu kitaplarda bir yer bulunamadı." if tr else "Nothing was found in these books.")
    for h in res["hits"]:
        console.print(f"\n[bold]{escape(h['citation'])}[/]  {h['url']}\n{escape(h['text'])}")
    return 0


def _cmd_verify(args: argparse.Namespace, console: Console) -> int:
    if args.save:
        console.print("[cyan]14.400 × 3 …[/]")
        save_audit()
    rep = load_audit()
    tr = args.lang == "tr"
    head = (("Mezheb", "Müntic", "İspatlanan", "Çürütülen", "Öncülleri çelişen", "Daha kuvvetlisi mümkin") if tr else
            ("School", "Productive", "Proved", "Refuted", "Premises clash", "Stronger possible"))
    table = Table(title="Müstakil denetim / Independent check")
    for h in head:
        table.add_column(h)
    for name, s in rep["schools"].items():
        table.add_row(name, *(str(x) for x in (s["productive"], s["sound"], s["unsound_count"], len(s["clashing_premises"]), len(s["weaker_than_possible"]))))
    console.print(table)
    return 0


def _cmd_prove(args: argparse.Namespace, console: Console) -> int:
    lang, tr = args.lang, args.lang == "tr"
    conclusion = (args.conclusion[0].upper(), args.conclusion[1]) if args.conclusion else None
    if conclusion and (conclusion[0] not in "AEIO" or conclusion[1] not in MODALITIES):
        console.print("[red]" + ("Netîceyi 'I mutlaqa_amma' gibi yazın." if tr else "Write the conclusion like 'I mutlaqa_amma'.") + "[/]")
        return 2
    res = prove_mood(args.school, args.figure, args.minor_form, args.minor_modality, args.major_form, args.major_modality,
                     conclusion=conclusion, wasf=args.wasf)
    if args.smt2:
        if res["conclusion"] is None:
            console.print("[yellow]" + ("Yazılacak bir netîce yok." if tr else "There is no conclusion to write.") + "[/]")
            return 1
        text = smtlib([tuple(x) for x in res["premises"]], ("S", "P", *res["conclusion"]), reading=SCHOOL_READING[res["school"]], wasf=args.wasf)
        Path(args.smt2).write_text(text, encoding="utf-8")
        console.print(f"→ {args.smt2}")
    shown = " ".join(res["conclusion"]) if res["conclusion"] else ""
    if res["proof"] is None:
        console.print("[yellow]" + (("İspatlanamaz; bir karşı örneği vardır" if tr else "Not provable; it has a counterexample") if shown
                                    else ("Bu öncüllerden bir netîce çıkmaz" if tr else "Nothing follows from these premises")) + (f": {shown}" if shown else "") + "[/]")
        return 1
    console.print(f"[bold cyan]{'İspatlandı' if tr else 'Proved'}: {shown}[/]")
    for i, lines in enumerate(res["proof"]["cases"], 1):
        if len(res["proof"]["cases"]) > 1:
            console.print(f"[bold]{f'{i}. kısım' if tr else f'Part {i}'}[/]")
        for line in lines:
            console.print(f"{'   ' * line['depth']}{line['n']:>3}. {line['text'][lang]} [dim]({line['why'][lang]})[/]", highlight=False)
    return 0


def _cmd_audit(args: argparse.Namespace, console: Console) -> int:
    school = LogicSchool(args.school)
    console.print(f"[cyan]Running vectorized semantic soundness audit ({school.value}, 8,192 models)...[/]")
    auditor = VectorizedSemanticAuditor()
    res = auditor.audit_engine(QiyasEngine(school=school))
    console.print(Panel(
        f"School: {res['school']}\n"
        f"Checked Productive Moods: {res['checked_productive']}\n"
        f"Verified Sound:           {res['verified_sound']}\n"
        f"Counterexamples Found:    {res['counterexamples_found']}",
        title="Vectorized Semantic Audit",
    ))
    return 0 if res["counterexamples_found"] == 0 else 1


def _cmd_chain(args: argparse.Namespace, console: Console) -> int:
    presets = {p["id"]: p for p in get_chain_presets()}
    preset = presets[args.preset]
    premises = [Proposition.make(p["subject"], p["predicate"], p["form"], p["modality"]) for p in preset["premises"]]
    t = preset["target"]
    target = Proposition.make(t["subject"], t["predicate"], t["form"], t["modality"])
    res = QiyasMurakkabProver().prove(premises, target)
    console.print(Panel(
        f"Preset: {preset['title']}\nTarget Found: {res.found} | Total Derived Nodes: {res.all_derived_count}",
        title="Qiyās Murakkab Chain Prover",
    ))
    tbl = Table(title="Mawṣūl al-Natāʾij Proof Steps")
    tbl.add_column("ID")
    tbl.add_column("Rule")
    tbl.add_column("Parents")
    tbl.add_column("Proposition (EN)")
    for node in res.mawsul_steps:
        tbl.add_row(str(node.node_id), node.rule, str(list(node.parents)), node.prop.render("en"))
    console.print(tbl)
    return 0


def _cmd_parse(args: argparse.Namespace, console: Console) -> int:
    parser = ArgumentParser()
    res = parser.analyze_text(args.text, school=args.school)
    console.print(Panel(f"Mode: {res['mode']}\nParsed Premises: {len(res['parsed_premises'])}", title="Trilingual NL Parser"))
    if res["mode"] == "syllogism":
        if res["is_productive"]:
            console.print(f"[bold green]Conclusion:[/] {res['conclusion']['rendered']['en']} | {res['conclusion']['rendered']['ar']}")
        else:
            console.print(f"[bold red]Sterile ({res['fallacy_code']}):[/] {res['failure_reason']['en']}")
    elif res["mode"] == "chain":
        console.print(f"Chain Target Proved: [bold]{res['found']}[/] (Derived nodes: {res['all_derived_count']})")
    else:
        console.print(f"Tanāquḍ: {res['tanaqud']['contradictory']['rendered']['en']}")
    return 0


def _cmd_burhan(args: argparse.Namespace, console: Console) -> int:
    syl = _make_syl(args.figure, args.minor_form, args.minor_mod, args.major_form, args.major_mod)
    res = BurhanAnalyzer().evaluate(
        syl,
        minor_matter=args.minor_matter,
        major_matter=args.major_matter,
        causal_role=args.causal_role,
        equivocal_middle=args.equivocal,
    )
    console.print(Panel(
        f"Five Art: {res['art']['en']} ({res['art']['ar']} / {res['art']['tr']})\n"
        f"Burhān Classification: {res['burhan_kind']}\n"
        f"Explanation: {res['burhan_explanation']['en']}",
        title="Mevâdd-ı Edille & Burhān Analysis",
    ))
    return 0


def _cmd_khulf(args: argparse.Namespace, console: Console) -> int:
    syl = _make_syl(args.figure, args.minor_form, args.minor_mod, args.major_form, args.major_mod)
    res = KhulfProver().prove_by_khulf(syl)
    if not res["is_productive"]:
        console.print(f"[red]{res['reason']['en']}[/]")
        return 1
    tbl = Table(title="Formal Burhān al-Khulf (Reductio ad Absurdum)")
    tbl.add_column("Step")
    tbl.add_column("English")
    tbl.add_column("Ottoman/TR")
    tbl.add_column("Arabic")
    for s in res["khulf_steps"]:
        tbl.add_row(str(s["step"]), s["en"], s["tr"], s["ar"])
    console.print(tbl)
    return 0


def _cmd_export(args: argparse.Namespace, console: Console) -> int:
    if args.heatmap:
        console.print(export_heatmap_latex(args.figure, args.minor_form, args.major_form))
        return 0
    syl = _make_syl(args.figure, args.minor_form, args.minor_mod, args.major_form, args.major_mod)
    res = QiyasEngine().evaluate(syl)
    if args.fmt == "latex":
        console.print(export_syllogism_latex(res))
    else:
        console.print(export_syllogism_markdown(res))
    return 0


def _cmd_cite(args: argparse.Namespace, console: Console) -> int:
    corpus = SourceCorpus()
    if args.rebuild or not corpus.all_topics():
        console.print("[cyan]Indexing source PDFs from Downloads...[/]")
        corpus.build_index()
    hits = corpus.get_citations(args.topic)
    if not hits:
        hits = corpus.search_live(args.topic, "gelenbevi") + corpus.search_live(args.topic, "tahrir")
    for cit in hits:
        console.print(Panel(cit.excerpt, title=f"{cit.book_title} — {f'Page {cit.page}' if cit.page else cit.as_dict()['status_label']['en']} ({cit.matched_term})"))
    if not hits:
        console.print(f"[yellow]No citations found for {args.topic!r}.[/]")
    return 0


def _cmd_repl(console: Console) -> int:
    console.print(Panel(
        "Interactive Muwajjahāt / Müveccehât Machine REPL\n"
        "Commands: mods | eval F MF MM MJF MJM | imm FORM MOD | parse <text> | quit",
        title="Muwajjahāt REPL",
    ))
    parser = ArgumentParser()
    while True:
        try:
            line = input("muwajjahat> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not line:
            continue
        if line.lower().startswith("parse "):
            try:
                out = parser.analyze_text(line[6:].strip())
                console.print(out)
            except Exception as exc:
                console.print(f"[red]Parse error: {exc}[/]")
            continue
        parts = line.split()
        cmd = parts[0].lower()
        if cmd in ("quit", "exit", "q"):
            break
        if cmd == "mods":
            t = Table(title="15 Core Muwajjahāt")
            t.add_column("ID"); t.add_column("Kind"); t.add_column("Ottoman/TR"); t.add_column("Arabic"); t.add_column("English")
            for mid in ALL_CORE_MODALITY_IDS:
                m = MODALITIES[mid]
                t.add_row(m.id, m.kind.value, m.label.tr, m.label.ar, m.label.en)
            console.print(t)
        elif cmd == "eval" and len(parts) == 6:
            ns = argparse.Namespace(
                figure=int(parts[1]), minor_form=parts[2], minor_mod=parts[3],
                major_form=parts[4], major_mod=parts[5], school="shamsiyya_gelenbevi",
                repair=True, counterexample=False,
            )
            try:
                _cmd_evaluate(ns, console)
            except Exception as exc:
                console.print(f"[red]Error: {exc}[/]")
        elif cmd == "imm" and len(parts) >= 3:
            ns = argparse.Namespace(
                subject="S", predicate="P", form=parts[1], mod=parts[2],
                op=parts[3] if len(parts) > 3 else "all", school="mutaakhkhirin",
            )
            try:
                _cmd_immediate(ns, console)
            except Exception as exc:
                console.print(f"[red]Error: {exc}[/]")
        else:
            console.print("[yellow]Unknown command or wrong arguments.[/]")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="muwajjahat", description="Muwajjahāt / Müveccehât Islamic Modal Logic Machine")
    sub = parser.add_subparsers(dest="command")

    p_eval = sub.add_parser("evaluate", help="Evaluate a modal syllogism")
    p_eval.add_argument("figure", type=int, choices=[1, 2, 3, 4])
    p_eval.add_argument("minor_form", choices=["A", "E", "I", "O", "a", "e", "i", "o"])
    p_eval.add_argument("minor_mod", choices=list(ALL_CORE_MODALITY_IDS))
    p_eval.add_argument("major_form", choices=["A", "E", "I", "O", "a", "e", "i", "o"])
    p_eval.add_argument("major_mod", choices=list(ALL_CORE_MODALITY_IDS))
    p_eval.add_argument("--school", default="shamsiyya_gelenbevi", choices=[s.value for s in LogicSchool])
    p_eval.add_argument("--lang", default="all", choices=["all", "tr", "en", "ar"])
    p_eval.add_argument("--repair", action="store_true", help="Suggest minimal 1-edit repairs if sterile")
    p_eval.add_argument("--counterexample", action="store_true", help="Search for a semantic countermodel if sterile")
    p_eval.add_argument("--ml-explain", action="store_true", help="Show DecisionTree split path for this figure/mood")

    p_imm = sub.add_parser("immediate", help="Compute Tanāquḍ, ʿAks Mustawī, and ʿAks al-Naqīḍ")
    p_imm.add_argument("form", choices=["A", "E", "I", "O", "a", "e", "i", "o"])
    p_imm.add_argument("mod", choices=list(MODALITIES.keys()))
    p_imm.add_argument("--subject", default="S")
    p_imm.add_argument("--predicate", default="P")
    p_imm.add_argument("--op", default="all", choices=["all", "tanaqud", "aks_mustawi", "aks_naqid"])
    p_imm.add_argument("--school", default="mutaakhkhirin", choices=["mutaakhkhirin", "qudama"])

    sub.add_parser("sweep", help="Run exhaustive 14,400-mood sweep & export CSV/JSON")
    sub.add_parser("schools", help="Compare all 14,400 moods across Shamsiyya, Qudama, and Farabi")
    sub.add_parser("ml", help="Train Decision Trees, Random Forests, Neural MLP, Fallacy Classifier & Embeddings")

    p_aud = sub.add_parser("audit", help="Run vectorized semantic soundness audit across all productive moods")
    p_aud.add_argument("--school", default="shamsiyya_gelenbevi", choices=["shamsiyya_gelenbevi", "qudama"])

    p_chain = sub.add_parser("chain", help="Run Qiyās Murakkab multi-step chain prover on a preset")
    p_chain.add_argument("preset", nargs="?", default="avicenna_substance", choices=[p["id"] for p in get_chain_presets()])

    p_parse = sub.add_parser("parse", help="Parse trilingual natural-language argument and evaluate")
    p_parse.add_argument("text")
    p_parse.add_argument("--school", default="shamsiyya_gelenbevi", choices=[s.value for s in LogicSchool])

    p_bur = sub.add_parser("burhan", help="Evaluate Epistemic Matter (Five Arts & Burhān Limmī/Innī)")
    p_bur.add_argument("figure", type=int, choices=[1, 2, 3, 4])
    p_bur.add_argument("minor_form", choices=["A", "E", "I", "O", "a", "e", "i", "o"])
    p_bur.add_argument("minor_mod", choices=list(ALL_CORE_MODALITY_IDS))
    p_bur.add_argument("major_form", choices=["A", "E", "I", "O", "a", "e", "i", "o"])
    p_bur.add_argument("major_mod", choices=list(ALL_CORE_MODALITY_IDS))
    p_bur.add_argument("--minor-matter", default="nazariyyat", choices=[m.value for m in EpistemicMatter])
    p_bur.add_argument("--major-matter", default="evveliyat", choices=[m.value for m in EpistemicMatter])
    p_bur.add_argument("--causal-role", default="cause_reality_and_mind", choices=[c.value for c in CausalRole])
    p_bur.add_argument("--equivocal", action="store_true")

    p_kh = sub.add_parser("khulf", help="Generate formal Burhān al-Khulf (reductio) proof")
    p_kh.add_argument("figure", type=int, choices=[1, 2, 3, 4])
    p_kh.add_argument("minor_form", choices=["A", "E", "I", "O", "a", "e", "i", "o"])
    p_kh.add_argument("minor_mod", choices=list(ALL_CORE_MODALITY_IDS))
    p_kh.add_argument("major_form", choices=["A", "E", "I", "O", "a", "e", "i", "o"])
    p_kh.add_argument("major_mod", choices=list(ALL_CORE_MODALITY_IDS))

    p_exp = sub.add_parser("export", help="Export syllogism or 15x15 heatmap as LaTeX or Markdown")
    p_exp.add_argument("figure", type=int, choices=[1, 2, 3, 4])
    p_exp.add_argument("minor_form", choices=["A", "E", "I", "O", "a", "e", "i", "o"])
    p_exp.add_argument("minor_mod", choices=list(ALL_CORE_MODALITY_IDS))
    p_exp.add_argument("major_form", choices=["A", "E", "I", "O", "a", "e", "i", "o"])
    p_exp.add_argument("major_mod", choices=list(ALL_CORE_MODALITY_IDS))
    p_exp.add_argument("--fmt", default="latex", choices=["latex", "markdown"])
    p_exp.add_argument("--heatmap", action="store_true")

    p_cite = sub.add_parser("cite", help="Query or build source citations from Burhān-ı Gelenbevî & Taḥrīr")
    p_cite.add_argument("topic", nargs="?", default="muwajjahat_overview")
    p_cite.add_argument("--rebuild", action="store_true")

    p_nis = sub.add_parser("nisab", help="Analyze Nisab-ı Erba‘a between two extension sets")
    p_nis.add_argument("a_name")
    p_nis.add_argument("a_items", help="Comma-separated items in A")
    p_nis.add_argument("b_name")
    p_nis.add_argument("b_items", help="Comma-separated items in B")

    p_def = sub.add_parser("define", help="Validate a Kavl-i Şârih definition (e.g., genus+differentia)")
    p_def.add_argument("definiendum")
    p_def.add_argument("--genus", default="Hayevân")
    p_def.add_argument("--diff", default="")
    p_def.add_argument("--proprium", default="")
    p_def.add_argument("--remote", action="store_true")

    p_crit = sub.add_parser("critique", help="Deep 7-layer Muwajjahāt, Kalām & Modern Philosophy critique (50 cases)")
    p_crit.add_argument("case_id", nargs="?", default="nasafi_ruyatullah", choices=list(CLASSICAL_CASES.keys()))
    p_crit.add_argument("--lang", default="tr", choices=["tr", "en"])
    p_crit.add_argument("--list", action="store_true", help="List all 28 classical & modern case studies")
    p_crit.add_argument("--category", default="all", choices=["all", *CASE_CATEGORIES.keys()])

    p_brg = sub.add_parser("bridge", help="Translate Muwajjahāt to Modern Modal & Temporal Logic (□/◇/G/F)")
    p_brg.add_argument("--table", action="store_true", help="Print the full 15-modality Kripke/Temporal mapping table")
    p_brg.add_argument("figure", nargs="?", type=int, default=1, choices=[1, 2, 3, 4])
    p_brg.add_argument("minor_form", nargs="?", default="A", choices=["A", "E", "I", "O", "a", "e", "i", "o"])
    p_brg.add_argument("minor_mod", nargs="?", default="daruriyya_mutlaqa", choices=list(ALL_CORE_MODALITY_IDS))
    p_brg.add_argument("major_form", nargs="?", default="A", choices=["A", "E", "I", "O", "a", "e", "i", "o"])
    p_brg.add_argument("major_mod", nargs="?", default="mumkina_amma", choices=list(ALL_CORE_MODALITY_IDS))
    p_brg.add_argument("--lang", default="tr", choices=["tr", "en"])

    p_mun = sub.add_parser("munazara", help="Run Âdâbu'l-Bahs ve'l-Münâzara formal disputation simulation")
    p_mun.add_argument("case_id", nargs="?", default="nasafi_ruyatullah", choices=list(CLASSICAL_CASES.keys()))
    p_mun.add_argument("--lang", default="tr", choices=["tr", "en"])

    p_src = sub.add_parser("search", help="Live search across 6 source books (Gelenbevî, Taḥrīr, al-Jumal, Tahdhīb, Mantık Risaleleri, Ṣaḥāʾif)")
    p_src.add_argument("query", help="Turkish or Arabic search query")
    p_src.add_argument(
        "--book",
        default="all",
        choices=["all", "gelenbevi", "tahrir", "khunaji_jumal", "taftazani_tahdhib", "mantik_risaleleri", "samarqandi_sahaif"],
    )
    p_src.add_argument("--max", type=int, default=6)

    p_ift = sub.add_parser("iftirad", help="Run formal Burhān al-Iftirāḍ (Ecthesis) proof on particular moods")
    p_ift.add_argument("figure", type=int, choices=[1, 2, 3, 4])
    p_ift.add_argument("minor_form", choices=["A", "E", "I", "O", "a", "e", "i", "o"])
    p_ift.add_argument("minor_mod", choices=list(ALL_CORE_MODALITY_IDS))
    p_ift.add_argument("major_form", choices=["A", "E", "I", "O", "a", "e", "i", "o"])
    p_ift.add_argument("major_mod", choices=list(ALL_CORE_MODALITY_IDS))
    p_ift.add_argument("--witness", default="D")
    p_ift.add_argument("--lang", default="tr", choices=["tr", "en"])

    p_mad = sub.add_parser("madula", help="Test Khūnajī Maʿdūla vs. Muḥaṣṣala & empty-subject truth asymmetry")
    p_mad.add_argument("--subject", default="Ankâ")
    p_mad.add_argument("--predicate", default="Basîr")
    p_mad.add_argument("--exists", action="store_true", help="Set subject existence True in Khārijiyya (default False)")
    p_mad.add_argument("--has-pred", action="store_true", help="Set subject_has_pred True (default False)")

    p_sha = sub.add_parser("sharti-algebra", help="Show al-Khūnajī truth table & inter-entailments for Sharṭiyyāt")
    p_sha.add_argument("kind", nargs="?", default="muttasila", choices=["muttasila", "haqiqiyya", "maniat_al_jam", "maniat_al_khuluww"])

    sub.add_parser("dawaran", help="Run al-Taftāzānī Dawarān & Imkān taxonomy showcase")

    p_mug = sub.add_parser("mugalata", help="Mugâlata / Safsata teşhis motoru ve katalogu")
    p_mug.add_argument("text", nargs="?", default="", help="Çözümlenecek Türkçe/Arapça/İngilizce kıyâs veya argüman")
    p_mug.add_argument("--catalog", action="store_true", help="14 klasik mugâlata türünü listele")
    p_mug.add_argument("--family", default="", choices=["", "lafzi", "manevi"])
    p_mug.add_argument("--school", default="shamsiyya_gelenbevi")
    p_mug.add_argument("--lang", default="tr", choices=["tr", "en"])

    p_soz = sub.add_parser("sozluk", help="Aranabilir Türkçe–Arapça–İngilizce Mantık Sözlüğü (37 terim)")
    p_soz.add_argument("query", nargs="?", default="", help="Aranacak terim (ör. tenakuz, mesruta, zabt)")
    p_soz.add_argument("--category", default="all")
    p_soz.add_argument("--lang", default="tr", choices=["tr", "en"])

    p_zab = sub.add_parser("zabt", help="Zabt Vecihleri (Hasr-ı Aklî) ağaçları, 15 Müveccehât matrisi & 16-darb elemesi")
    p_zab.add_argument("tree_id", nargs="?", default="muwajjahat_15")
    p_zab.add_argument("--list", action="store_true", help="7 Zabt Vecihleri ağacını listele")
    p_zab.add_argument("--matrix", action="store_true", help="15 Müveccehât'ın çakışmasız 4-koordinat Zabt matrisini göster")
    p_zab.add_argument("--figure", type=int, default=0, choices=[0, 1, 2, 3, 4], help="Şekl 1–4 için 16-darb eleme tablosu")
    p_zab.add_argument("--modality", default="daruriyya_mutlaqa", choices=list(ALL_CORE_MODALITY_IDS))
    p_zab.add_argument("--school", default="shamsiyya_gelenbevi")
    p_zab.add_argument("--lang", default="tr", choices=["tr", "en"])

    p_sah = sub.add_parser("sahaif", help="al-Ṣaḥāʾif al-Ilāhiyya (Devr/Teselsül, Vücûd/Hâl, Tercîh) & Mîzânü'l-Ezhân")
    p_sah.add_argument("--dawr", action="store_true", help="Devr-i Musarrah / Muzmar / Teselsül örnek denetimini çalıştır")
    p_sah.add_argument("--ontology", action="store_true", help="Mevcûd / Vücûdî / Ma‘dûm / Ademî / Hâl sınıflandırmasını göster")
    p_sah.add_argument("--tarjih", action="store_true", help="Tercîh Bilâ Müreccih vs. Muhtâr İrâde testini göster")
    p_sah.add_argument("--taxonomy", action="store_true", help="Sahâif Umûr-ı Âmme 6 bölümünü listele")
    p_sah.add_argument("--lang", default="tr", choices=["tr", "en"])

    p_pkg = sub.add_parser("package", help="Build downloadable Portable ZIP, Offline HTML, and Compendium under dist/")
    p_pkg.add_argument("--out-dir", default="", help="Optional output folder (defaults to ./dist)")

    p_tah = sub.add_parser("tahlil", help="Tahlîl-i Kıyâs: Hedef netîceden tersine geçerli kıyâs öncülleri sentezle")
    p_tah.add_argument("form", choices=["A", "E", "I", "O", "a", "e", "i", "o"])
    p_tah.add_argument("modality", choices=list(ALL_CORE_MODALITY_IDS))
    p_tah.add_argument("--subject", default="İnsan")
    p_tah.add_argument("--predicate", default="Canlı")
    p_tah.add_argument("--middle", default="Nâtık")
    p_tah.add_argument("--school", default="shamsiyya_gelenbevi")
    p_tah.add_argument("--exact", action="store_true")
    p_tah.add_argument("--limit", type=int, default=8)
    p_tah.add_argument("--lang", default="tr", choices=["tr", "en"])

    p_vah = sub.add_parser("vahdet", help="Vahdet-i Semâniye: 8 Tenâkuz şartını sahte çelişki misâllerinde denetle")
    p_vah.add_argument("--preset", default="sarap_kup")
    p_vah.add_argument("--list", action="store_true")
    p_vah.add_argument("--lang", default="tr", choices=["tr", "en"])

    p_red = sub.add_parser("reduce", help="Şekl 1–4 için tüm İrcâ (Aks, Hulf, İftirâz) yolları & 3 Mezheb karşılaştırması")
    p_red.add_argument("figure", type=int, choices=[1, 2, 3, 4])
    p_red.add_argument("minor_form", choices=["A", "E", "I", "O", "a", "e", "i", "o"])
    p_red.add_argument("minor_mod", choices=list(ALL_CORE_MODALITY_IDS))
    p_red.add_argument("major_form", choices=["A", "E", "I", "O", "a", "e", "i", "o"])
    p_red.add_argument("major_mod", choices=list(ALL_CORE_MODALITY_IDS))
    p_red.add_argument("--school", default="shamsiyya_gelenbevi", choices=[s.value for s in LogicSchool])
    p_red.add_argument("--subject", default="S")
    p_red.add_argument("--middle", default="M")
    p_red.add_argument("--predicate", default="P")
    p_red.add_argument("--dossier", default="", help="Opsiyonel HTML akademik dosya çıktı yolu")
    p_red.add_argument("--lang", default="tr", choices=["tr", "en"])

    p_art = sub.add_parser("art", help="Mîzân & Şecere: İbn Sînâcı Kripke Karşı-Örnek, Tenâkuz Karesi & İspat Ağacı SVG")
    p_art.add_argument("--mode", default="countermodel", choices=["countermodel", "square", "tree"])
    p_art.add_argument("--figure", type=int, default=1, choices=[1, 2, 3, 4])
    p_art.add_argument("--minor-form", default="A", choices=["A", "E", "I", "O", "a", "e", "i", "o"])
    p_art.add_argument("--minor-mod", default="mumkina_amma", choices=list(ALL_CORE_MODALITY_IDS))
    p_art.add_argument("--major-form", default="A", choices=["A", "E", "I", "O", "a", "e", "i", "o"])
    p_art.add_argument("--major-mod", default="daruriyya_mutlaqa", choices=list(ALL_CORE_MODALITY_IDS))
    p_art.add_argument("--school", default="shamsiyya_gelenbevi", choices=[s.value for s in LogicSchool])
    p_art.add_argument("--modality", default="mashruta_khassa", choices=list(ALL_CORE_MODALITY_IDS))
    p_art.add_argument("--subject", default="İnsan")
    p_art.add_argument("--middle", default="Canlı")
    p_art.add_argument("--predicate", default="Hareket")
    p_art.add_argument("--preset", default="avicenna_substance")
    p_art.add_argument("--out", default="", help="Opsiyonel SVG çıktı dosya yolu")
    p_art.add_argument("--lang", default="tr", choices=["tr", "en"])

    p_sht = sub.add_parser("sharti", help="Kemâl-i Şartiyyât: Munfasılateyn, Muttasıla+Munfasıla, Hamlî+Muttasıla & Aks-i Nakîz")
    p_sht.add_argument("--mode", default="munfasilatayn", choices=["munfasilatayn", "mixed", "hamliyya", "immediate"])
    p_sht.add_argument("--lang", default="tr", choices=["tr", "en"])

    p_qan = sub.add_parser("qanun", help="14.400 Darblı Karar Ağacından Saf Mantık Kānûnlarını Çıkar & Doğrula")
    p_qan.add_argument("--min-support", type=int, default=40)
    p_qan.add_argument("--out", default="", help="Opsiyonel Feature SVG yolu")
    p_qan.add_argument("--lang", default="tr", choices=["tr", "en"])

    p_trs = sub.add_parser("treatise", help="Çok-öncüllü Türkçe/Arapça/İngilizce Risâle & Kelâm Argümanı Denetle")
    p_trs.add_argument("text", nargs="?", default="", help="Metin (boşsa --preset kullanılır)")
    p_trs.add_argument("--preset", default="gelenbevi_huduth_chain")
    p_trs.add_argument("--school", default="shamsiyya_gelenbevi", choices=[s.value for s in LogicSchool])
    p_trs.add_argument("--out", default="", help="Opsiyonel SVG çıktı yolu")
    p_trs.add_argument("--lang", default="tr", choices=["tr", "en"])

    p_mud = sub.add_parser("mudmar", help="Kıyâs-ı Muzmar (Enthymeme): Gizli öncülü (matviyye) bul & SVG çiz")
    p_mud.add_argument("--preset", default="zeyd_hadis")
    p_mud.add_argument("--school", default="shamsiyya_gelenbevi", choices=[s.value for s in LogicSchool])
    p_mud.add_argument("--out", default="", help="Opsiyonel SVG çıktı yolu")
    p_mud.add_argument("--lang", default="tr", choices=["tr", "en"])

    p_tam = sub.add_parser("tamthil", help="Kıyâs-ı Temsîlî (Usûlî Analoji) & 5 Kavâdih Denetimi")
    p_tam.add_argument("--preset", default="hamr_nebiz")
    p_tam.add_argument("--qawadih", default="", help="Virgülle ayrılmış kadhler (ör: naqd,farq)")
    p_tam.add_argument("--lang", default="tr", choices=["tr", "en"])

    p_hsr = sub.add_parser("hasr", help="Kaziyye-i Hasriyye (Yalnızca / İnnemâ / İllâ) Tahlîli")
    p_hsr.add_argument("--subject", default="İnsan")
    p_hsr.add_argument("--predicate", default="Nâtık")
    p_hsr.add_argument("--kind", default="only_subject", choices=["only_subject", "only_predicate", "biconditional"])
    p_hsr.add_argument("--modality", default="daruriyya_mutlaqa", choices=list(ALL_CORE_MODALITY_IDS))
    p_hsr.add_argument("--lang", default="tr", choices=["tr", "en"])

    p_umr = sub.add_parser("umur", help="Umûr-ı âmme: mezhebler, deliller, itirazlar ve modern karşılığı")
    p_umr.add_argument("question", nargs="?", default="", help="Mesele id'si (boşsa liste)")
    p_umr.add_argument("--school", default="shamsiyya_gelenbevi", choices=[s.value for s in LogicSchool])
    p_umr.add_argument("--lang", default="tr", choices=["tr", "en"])

    p_ask = sub.add_parser("ask", help="Üç kitapta mânâya göre ara (Türkçe, Arapça veya İngilizce soru)")
    p_ask.add_argument("question")
    p_ask.add_argument("--per-book", type=int, default=2, choices=range(1, 11))
    p_ask.add_argument("--lang", default="tr", choices=["tr", "en"])

    p_std = sub.add_parser("study", help="Hatâlarınıza göre ilerleyen ders yolu")
    p_std.add_argument("--lesson", default="", choices=["", *study.LESSON_BY_ID])
    p_std.add_argument("--lang", default="tr", choices=["tr", "en"])

    p_ver = sub.add_parser("verify", help="Makinenin bütün hükümlerini müstakil denetleyici ile karşılaştır")
    p_ver.add_argument("--save", action="store_true", help="Denetimi yeniden çalıştır ve data/independent_audit.json dosyasını yenile")
    p_ver.add_argument("--lang", default="tr", choices=["tr", "en"])

    p_prv = sub.add_parser("prove", help="Bir darbın netîcesini her büyüklükteki model için ispatla (burhân-ı hulf)")
    p_prv.add_argument("figure", type=int, choices=[1, 2, 3, 4])
    for premise in ("minor", "major"):
        p_prv.add_argument(f"{premise}_form", choices=list("AEIO"))
        p_prv.add_argument(f"{premise}_modality", choices=ALL_CORE_MODALITY_IDS)
    p_prv.add_argument("--conclusion", nargs=2, metavar=("FORM", "MODALITY"), help="Verilmezse makinenin netîcesi")
    p_prv.add_argument("--school", default=LogicSchool.SHAMSIYYA_GELENBEVI.value, choices=[s.value for s in LogicSchool])
    p_prv.add_argument("--wasf", default="ma_dama", choices=["ma_dama", "bi_shart"], help="Meşrûta: vasıf sürdükçe / vasıf şartıyla")
    p_prv.add_argument("--smt2", default="", help="Aynı soruyu Z3 veya cvc5 için bu dosyaya yaz (unsat = geçerli)")
    p_prv.add_argument("--lang", default="tr", choices=["tr", "en"])

    p_wit = sub.add_parser("witnesses", help="İhtilâflı kâideler: kim ne demiş (İbn Arafe), makine ne veriyor, hangi okuyuşta geçerli")
    p_wit.add_argument("--lang", default="tr", choices=["tr", "en"])

    p_shm = sub.add_parser("shamela", help="Şâmile'de canlı ara (Arapça ibâreler mcp.shamela.ws adresine gönderilir)")
    p_shm.add_argument("question")
    p_shm.add_argument("--scope", default="mantiq", choices=list(shamela_live.SCOPES))
    p_shm.add_argument("--limit", type=int, default=6, choices=range(1, 21))
    p_shm.add_argument("--lang", default="tr", choices=["tr", "en"])

    sub.add_parser("index-books", help="Kendi PDF'lerinizin metnini mânâ aramasına ekle (yalnız bu bilgisayarda kalır)")

    p_cmp = sub.add_parser("compendium", help="Generate complete bilingual Muwajjahāt Markdown compendium")
    p_cmp.add_argument("--out", default="", help="Optional output .md file path")

    p_serve = sub.add_parser("serve", help="Launch FastAPI Web Playground")
    p_serve.add_argument("--host", default="127.0.0.1")
    p_serve.add_argument("--port", type=int, default=8000)
    p_serve.add_argument("--open", action="store_true", help="Open web UI in default browser")

    sub.add_parser("repl", help="Start interactive REPL")
    return parser


def main(argv: list[str] | None = None) -> int:
    _ensure_utf8()
    console = Console()
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "evaluate":
        return _cmd_evaluate(args, console)
    if args.command == "immediate":
        return _cmd_immediate(args, console)
    if args.command == "sweep":
        return _cmd_sweep(console)
    if args.command == "schools":
        return _cmd_schools(console)
    if args.command == "ml":
        return _cmd_ml(console)
    if args.command == "audit":
        return _cmd_audit(args, console)
    if args.command == "umur":
        return _cmd_umur(args, console)
    if args.command == "witnesses":
        return _cmd_witnesses(args, console)
    if args.command == "shamela":
        return _cmd_shamela(args, console)
    if args.command == "ask":
        return _cmd_ask(args, console)
    if args.command == "study":
        return _cmd_study(args, console)
    if args.command == "prove":
        return _cmd_prove(args, console)
    if args.command == "verify":
        return _cmd_verify(args, console)
    if args.command == "index-books":
        n = meaning_search.build_local_index()
        if n:
            console.print(f"{n} parça eklendi / passages added → {meaning_search.LOCAL_INDEX_PATH}")
        else:
            console.print("Metni okunabilen PDF bulunamadı. PDF'leri 'sources' klasörüne koyun veya MUWAJJAHAT_SOURCES değişkenini ayarlayın.\n"
                          "No PDF with readable text was found. Put your PDFs in the 'sources' folder or set MUWAJJAHAT_SOURCES.")
        return 0
    if args.command == "chain":
        return _cmd_chain(args, console)
    if args.command == "parse":
        return _cmd_parse(args, console)
    if args.command == "burhan":
        return _cmd_burhan(args, console)
    if args.command == "khulf":
        return _cmd_khulf(args, console)
    if args.command == "export":
        return _cmd_export(args, console)
    if args.command == "cite":
        return _cmd_cite(args, console)
    if args.command == "nisab":
        a_set = [x.strip() for x in args.a_items.split(",") if x.strip()]
        b_set = [x.strip() for x in args.b_items.split(",") if x.strip()]
        out = TasavvuratEngine().analyze_four_relations(
            ConceptTerm.from_list(args.a_name, a_set),
            ConceptTerm.from_list(args.b_name, b_set),
        )
        console.print(Panel(
            f"Relation: {out['label']['en']}\nTR: {out['label']['tr']}\nAR: {out['label']['ar']}\n"
            f"Complements: {out['complement_relation']['label']['en']}",
            title=f"Nisab-ı Erba‘a: {args.a_name} vs {args.b_name}",
        ))
        return 0
    if args.command == "define":
        comps = []
        if args.genus:
            comps.append({"term": args.genus, "predicable": "jins", "proximate": not args.remote})
        if args.diff:
            comps.append({"term": args.diff, "predicable": "fasl", "proximate": True})
        if args.proprium:
            comps.append({"term": args.proprium, "predicable": "khassa", "proximate": True})
        out = TasavvuratEngine().validate_definition(args.definiendum, comps)
        console.print(Panel(
            f"Kind: {out['kind']}\nEN: {out['explanation']['en']}\nTR: {out['explanation']['tr']}\nAR: {out['explanation']['ar']}",
            title=f"Kavl-i Şârih: {args.definiendum}",
        ))
        return 0
    if args.command == "critique":
        lang = args.lang
        if getattr(args, "list", False):
            lt = Table(title=f"Muwajjahāt Case Library ({len(CLASSICAL_CASES)} Cases)")
            lt.add_column("ID", style="cyan"); lt.add_column("Category"); lt.add_column("Fig"); lt.add_column("Modalities"); lt.add_column("Title")
            for cid, item in CLASSICAL_CASES.items():
                if args.category != "all" and item.category != args.category:
                    continue
                lt.add_row(
                    cid,
                    CASE_CATEGORIES[item.category][lang],
                    f"F{item.figure}",
                    f"{item.minor_form}:{item.minor_modality} + {item.major_form}:{item.major_modality}",
                    item.title_tr if lang == "tr" else item.title_en,
                )
            console.print(lt)
            return 0
        c = CLASSICAL_CASES[args.case_id]
        res = DeepMuwajjahatCritic().critique(
            figure=c.figure, subject=c.subject, middle=c.middle, predicate=c.predicate,
            minor_form=c.minor_form, minor_modality=c.minor_modality,
            major_form=c.major_form, major_modality=c.major_modality,
            minor_matter=c.minor_matter, major_matter=c.major_matter,
            causal_role=c.causal_role, case_id=c.id,
        )
        pe = res["primary_evaluation"]
        conc_txt = pe["conclusion"]["rendered"][lang] if pe["conclusion"] else f"AKÎM ({pe['fallacy_code']})"
        bk = res["modal_sensitivity_225"]["buckets"]
        title = c.title_tr if lang == "tr" else c.title_en
        ctx = c.context_tr if lang == "tr" else c.context_en
        console.print(Panel(
            f"{ctx}\n\n"
            f"Suğrâ: {pe['minor']['rendered'][lang]}\n"
            f"Kübrâ: {pe['major']['rendered'][lang]}\n"
            f"Netîce: [bold cyan]{conc_txt}[/]\n"
            f"225 Cihet Dağılımı -> Zarûret/Devâm: {bk['necessity_or_perpetuity']}, Fi‘lî: {bk['actuality_fiiliyya']}, İmkân: {bk['possibility_imkan']}, Akîm: {bk['sterile']}\n"
            f"Mâdde / Sanat: {res['epistemic_audit']['art'][lang]} | İştirâk Stres Testi: {res['equivocation_stress_test']['art'][lang]}",
            title=title,
        ))
        pts = c.modal_critique_points_tr if lang == "tr" else c.modal_critique_points_en
        console.print(Panel("\n".join(pts), title="Müveccehât Tenkid Noktaları" if lang == "tr" else "Muwajjahāt Critique Points"))
        mb = res["modern_modal_bridge"]
        mb_lines = [
            f"Suğrâ / Minor: {mb['minor']['formula']}  [{mb['minor']['kripke_frame']}]",
            f"Kübrâ / Major: {mb['major']['formula']}  [{mb['major']['kripke_frame']}]",
            f"Netîce / Conc: {mb['conclusion']['formula'] if mb['conclusion'] else 'AKÎM (No Shamsiyya Conclusion)'}",
            f"Not / Note: {mb['s5_vs_shamsiyya_note'][lang]}",
        ]
        console.print(Panel("\n".join(mb_lines), title="Modern Modal & Temporal Logic Bridge (□/◇/G/F)"))
        if res["attack_vectors"]:
            at = Table(title="Otomatik İtirâz Vektörleri" if lang == "tr" else "Automated Attack Vectors")
            at.add_column("Tip"); at.add_column("Açıklama"); at.add_column("Yeni Hüküm")
            for a in res["attack_vectors"]:
                at.add_row(a["attack_type"], a[lang], a["resulting_verdict"])
            console.print(at)
        if res["counter_syllogism_analysis"]:
            ca = res["counter_syllogism_analysis"]
            console.print(Panel(ca["defense_note"][lang], title=ca["title"][lang]))
        return 0
    if args.command == "bridge":
        brg = ModernModalBridge()
        lang = args.lang
        if args.table:
            bt = Table(title="15 Müveccehe ↔ Modern Kripke / Prior Modal Karşılıkları")
            bt.add_column("Kod"); bt.add_column("Müveccehe"); bt.add_column("Kripke / Zaman Çerçevesi"); bt.add_column("Formül (A)")
            for r in brg.get_all_mappings():
                bt.add_row(r["code"], f"{r['tr']} ({r['modality_id']})", r["kripke_frame"], r["symbolic_a"])
            console.print(bt)
            return 0
        syl = _make_syl(args.figure, args.minor_form, args.minor_mod, args.major_form, args.major_mod)
        out = brg.analyze_syllogism(syl)
        console.print(Panel(
            f"Minor: {out['minor']['formula']} [{out['minor']['kripke_frame']}]\n"
            f"Major: {out['major']['formula']} [{out['major']['kripke_frame']}]\n"
            f"Conclusion: {out['conclusion']['formula'] if out['conclusion'] else 'Sterile in Shamsiyya'}\n"
            f"Shamsiyya={out['shamsiyya_productive']} | Qudama={out['qudama_productive']} | Farabi/S5={out['farabi_productive']}\n\n"
            f"{out['s5_vs_shamsiyya_note'][lang]}",
            title=f"Modern Modal Bridge — Figure {args.figure}",
        ))
        return 0
    if args.command == "munazara":
        lang = args.lang
        sim = MunazaraEngine().simulate_disputation(case_id=args.case_id)
        t_title = sim["title_tr"] if lang == "tr" else sim["title_en"]
        v_text = sim["verdict_tr"] if lang == "tr" else sim["verdict_en"]
        console.print(Panel(f"{sim['title_ar']}\nHakem Hükmü / Verdict: [bold magenta]{v_text}[/]", title=t_title))
        for trn in sim["turns"]:
            m_title = trn["title_tr"] if lang == "tr" else trn["title_en"]
            m_body = trn["body_tr"] if lang == "tr" else trn["body_en"]
            console.print(Panel(m_body, title=f"#{trn['turn_number']} [{trn['speaker']}] — {m_title} ({trn['title_ar']})"))
        return 0
    if args.command == "search":
        hits = SourceCorpus().search_live(args.query, book_id=args.book, max_hits=args.max)
        if not hits:
            console.print(f"[yellow]No matches for {args.query!r} in {args.book}.[/]")
            return 0
        for h in hits:
            console.print(Panel(h.excerpt, title=f"{h.book_title} — {f's. {h.page}' if h.page else h.as_dict()['status_label']['tr']} ({h.matched_term})"))
        return 0
    if args.command == "iftirad":
        syl = _make_syl(args.figure, args.minor_form, args.minor_mod, args.major_form, args.major_mod)
        out = IftiradProver().prove_by_iftirad(syl, witness_name=args.witness)
        lang = args.lang
        if not out["applicable"]:
            console.print(Panel(out["reason_tr"] if lang == "tr" else out["reason_en"], title="Burhân-ı İftirâz (Uygulanamaz)"))
            return 0
        lines = [f"{s['step']}. [{s['rule']}] {s[lang]}" for s in out["steps"]]
        console.print(Panel("\n".join(lines), title=f"Burhân-ı İftirâz (Ecthesis) — {out['mood']}"))
        return 0
    if args.command == "madula":
        p_aff = MadulaProposition(args.subject, args.predicate, True, TermStatus.MUHASSAL, TermStatus.MADUL, ExistenceReading.KHARIJIYYA)
        p_neg = MadulaProposition(args.subject, args.predicate, False, TermStatus.MUHASSAL, TermStatus.MUHASSAL, ExistenceReading.KHARIJIYYA)
        r1 = MadulaEngine.evaluate_truth(p_aff, subject_exists=args.exists, subject_has_pred=args.has_pred)
        r2 = MadulaEngine.evaluate_truth(p_neg, subject_exists=args.exists, subject_has_pred=args.has_pred)
        pair = MadulaEngine.analyze_pair(p_aff, p_neg)
        console.print(Panel(
            f"1) Mûcebe-i Ma‘dûle [{p_aff.render('tr')}]: Truth={r1['truth_value']} ({r1['reason']['tr']})\n"
            f"2) Sâlibe-i Muhassala [{p_neg.render('tr')}]: Truth={r2['truth_value']} ({r2['reason']['tr']})\n\n"
            f"Relation (Cümel s. 1–2): {pair['relation']} — {pair['description']['tr']}",
            title=f"Ma‘dûle vs. Muhassala ({args.subject}, exists={args.exists})",
        ))
        return 0
    if args.command == "sharti-algebra":
        out = ShartiAlgebraEngine.inter_entailments(args.kind)
        t = Table(title=f"Şartiyyât Cebri & İstilzâmlar: {args.kind} (Kitâbü'l-Cümel s. 3)")
        t.add_column("P"); t.add_column("Q"); t.add_column("Truth")
        for row in out["truth_table"]:
            t.add_row(str(row["P"]), str(row["Q"]), str(row["truth"]))
        console.print(t)
        ent_txt = "\n".join(f"• {e['expr']} — {e['note_tr']}" for e in out["entailments"])
        console.print(Panel(f"{out['rule']['tr']}\n\n{ent_txt}", title="Cümel İstilzâmları"))
        return 0
    if args.command == "dawaran":
        sample_obs = [
            {"hararet": True, "ates": True, "gece": False, "galiyan": True},
            {"hararet": True, "ates": True, "gece": True, "galiyan": True},
            {"hararet": False, "ates": False, "gece": True, "galiyan": False},
            {"hararet": False, "ates": False, "gece": False, "galiyan": False},
        ]
        res = TamthilIstiqraEngine.run_dawaran(sample_obs, "galiyan")
        dt = Table(title="Deverân Analizi (Tehzîb s. 13) -> Hedef: galiyan (Kaynama)")
        dt.add_column("Aday İllet"); dt.add_column("Skor"); dt.add_column("Deverân-ı Tâm?")
        for c in res["candidates"]:
            dt.add_row(c["candidate"], str(c["concomitance_score"]), str(c["is_dawaran_tamm"]))
        console.print(dt)
        it = Table(title="5 Aqsâm al-İmkân (Cümel s. 2 & Tehzîb s. 24)")
        it.add_column("ID"); it.add_column("TR"); it.add_column("Sembol"); it.add_column("Kaynak")
        for x in DalalaAndOppositionsEngine.get_imkan_taxonomy():
            it.add_row(x["id"], x["tr"], x["symbolic"], x["citation"])
        console.print(it)
        return 0
    if args.command == "mugalata":
        det = MugalataDetector()
        lang = args.lang
        if args.catalog or not args.text.strip():
            items = det.get_catalog(family=args.family or None)
            mt = Table(title=f"Klasik Mugâlata / Safsata Kataloğu ({len(items)} Tür)")
            mt.add_column("Kod", style="cyan"); mt.add_column("Nev‘"); mt.add_column("Türkçe Adı"); mt.add_column("Arapça"); mt.add_column("Kaynak")
            for x in items:
                mt.add_row(x["code"], x["family"], x["tr"], x["ar"], x["source"])
            console.print(mt)
            return 0
        out = det.diagnose_text(args.text, school=args.school)
        console.print(Panel(out["verdict_tr"] if lang == "tr" else out["verdict_en"], title="Mugâlata Teşhis Sonucu"))
        if out["findings"]:
            ft = Table(title="Tesbit Edilen Mugâlatalar / Uyarılar")
            ft.add_column("Kod", style="red"); ft.add_column("Şiddet"); ft.add_column("Başlık"); ft.add_column("Açıklama"); ft.add_column("Çâre")
            for f in out["findings"]:
                ft.add_row(
                    f["code"], f["severity"],
                    f["title_tr"] if lang == "tr" else f["title_en"],
                    f["detail_tr"] if lang == "tr" else f["detail_en"],
                    f["remedy_tr"] if lang == "tr" else f["remedy_en"],
                )
            console.print(ft)
        return 0
    if args.command == "sozluk":
        items = search_glossary(query=args.query, category=args.category)
        lang = args.lang
        gt = Table(title=f"Klasik Mantık Sözlüğü ({len(items)} terim)")
        gt.add_column("ID", style="cyan"); gt.add_column("Kategori"); gt.add_column("Türkçe"); gt.add_column("Arapça"); gt.add_column("Tanım"); gt.add_column("Kaynak")
        for item in items:
            gt.add_row(
                item["id"], item["category"], item["tr"], item["ar"],
                item["definition_tr"] if lang == "tr" else item["definition_en"],
                item["source"],
            )
        console.print(gt)
        return 0
    if args.command == "zabt":
        zeng = ZabtVecihleriEngine()
        lang = args.lang
        if args.list:
            zt = Table(title="Zabt Vecihleri / Hasr-ı Aklî Ağaçları (7 Kanonik Taksim)")
            zt.add_column("ID", style="cyan"); zt.add_column("Uç / Yaprak"); zt.add_column("Başlık"); zt.add_column("Arapça"); zt.add_column("Hasr Tam mı?")
            for t in zeng.list_trees():
                zt.add_row(t["id"], str(t["expected_leaves"]), t["title_tr"] if lang == "tr" else t["title_en"], t["title_ar"], str(t["is_exhaustive_valid"]))
            console.print(zt)
            return 0
        if args.matrix:
            mat = zeng.compute_muwajjahat_zabt_matrix()
            mt = Table(title=f"15 Müveccehât Zabt Koordinat Matrisi (Çakışmasız: {mat['collision_free']} · {mat['unique_coordinate_count']}/15)")
            mt.add_column("#"); mt.add_column("Kod", style="cyan"); mt.add_column("İsim"); mt.add_column("Nev‘"); mt.add_column("Kuvvet"); mt.add_column("Süre/Vasıf"); mt.add_column("Kayıt (Lâ-devâm/Lâ-zarûret)")
            for r in mat["rows"]:
                mt.add_row(str(r["index"]), r["code"], r["tr"] if lang == "tr" else r["en"], r["kind"], r["base_force"], r["temporal_scope"], r["restriction"])
            console.print(mt)
            return 0
        if args.figure in (1, 2, 3, 4):
            fz = zeng.compute_dynamic_figure_zabt(args.figure, school=args.school, modality=args.modality)
            console.print(Panel(fz["rule_summary"][lang], title=f"Şekl {fz['figure']} 16-Darb Zabt Elemesi ({fz['productive_count']}/16 Müntic)"))
            ft = Table(title=f"Mezheb: {fz['school']} · Cihet: {fz['modality']}")
            ft.add_column("Darb"); ft.add_column("Hüküm"); ft.add_column("Netîce / Fesâd Kodu"); ft.add_column("İzah")
            for r in fz["rows"]:
                status = "[green]MÜNTİC[/]" if r["is_productive"] else "[red]AKÎM[/]"
                code = f"→ {r['conclusion_form']}:{r['conclusion_modality']}" if r["is_productive"] else (r["fallacy_code"] or "-")
                ft.add_row(r["mood"], status, code, r["reason_tr"] if lang == "tr" else r["reason_en"])
            console.print(ft)
            return 0

        tree = zeng.get_tree(args.tree_id)
        val = tree.validate_exhaustiveness()
        rtree = Tree(f"[bold cyan]{tree.title_tr if lang == 'tr' else tree.title_en}[/] ({tree.title_ar}) — {val['actual_leaves']}/{val['expected_leaves']} uç")

        def _fill_tree(parent: Tree, node) -> None:
            for ch in node.children:
                lbl = ch.label_tr if lang == "tr" else ch.label_en
                if ch.is_leaf:
                    txt = f"[green]{ch.leaf_code}[/]: {lbl} — [dim]{ch.example_tr if lang == 'tr' else ch.example_en}[/]"
                    parent.add(txt)
                else:
                    branch = parent.add(f"[bold]{lbl}[/] [dim]({ch.label_ar})[/]")
                    _fill_tree(branch, ch)

        _fill_tree(rtree, tree.root)
        console.print(rtree)
        return 0
    if args.command == "sahaif":
        lang = args.lang
        if args.taxonomy or not (args.dawr or args.ontology or args.tarjih):
            st = Table(title="es-Sahâifü'l-İlâhiyye — Umûr-ı Âmme (6 Sahîfe)")
            st.add_column("Sahîfe"); st.add_column("Sayfa"); st.add_column("Başlık"); st.add_column("Arapça")
            for item in SahaifOntologyEngine.get_sahaif_umuri_amme_taxonomy():
                st.add_row(str(item["sahifa"]), item["pages"], item[lang], item["ar"])
            console.print(st)
        if args.dawr:
            res_cycle = DawrTasalsulEngine.audit_causal_graph([("A", "B"), ("B", "C"), ("C", "A")], infinite_chain=True)
            lines = [f"• [{d['code']}] {d[lang]}" for d in res_cycle["defects"]]
            console.print(Panel("\n".join(lines), title="Semerkandî Devr-i Muzmar & Teselsül Denetimi"))
        if args.ontology:
            ot = Table(title="Semerkandî Ontoloji Kategorileri (Sahâif s. 93–96)")
            ot.add_column("Kategori"); ot.add_column("Açıklama")
            for kw in (
                dict(exists_externally=True, positive_conceptual_attribute=True),
                dict(exists_externally=False, positive_conceptual_attribute=True, mental_only=True),
                dict(exists_externally=False, positive_conceptual_attribute=False, mental_only=True),
                dict(exists_externally=False, positive_conceptual_attribute=False, mental_only=False),
                dict(exists_externally=False, positive_conceptual_attribute=True, intermediary_hal=True),
            ):
                r = SahaifOntologyEngine.classify_ontological_status(**kw)
                ot.add_row(r["category"], r[lang])
            console.print(ot)
        if args.tarjih:
            t_bad = DawrTasalsulEngine.evaluate_tarjih(["Varlık", "Yokluk"])
            t_ok = DawrTasalsulEngine.evaluate_tarjih(["Varlık", "Yokluk"], voluntary_agent=True)
            console.print(Panel(f"1) {t_bad['verdict_code']}: {t_bad[lang]}\n2) {t_ok['verdict_code']}: {t_ok[lang]}", title="Tercîh Bilâ Müreccih (s. 152)"))
        return 0
    if args.command == "package":
        out_dir = Path(args.out_dir) if args.out_dir else None
        summary = MachinePackager().build_all(out_dir)
        pt = Table(title=f"İndirilebilir Mantık Makinesi Paketleri (v{summary['version']})")
        pt.add_column("Tür"); pt.add_column("Dosya"); pt.add_column("Boyut (KB)"); pt.add_column("Yol")
        for a in summary["artifacts"]:
            pt.add_row(a["kind"], a["name"], f"{a['size_bytes'] / 1024:.1f}", a["path"])
        console.print(pt)
        return 0
    if args.command == "tahlil":
        res = TahlilEngine().synthesize_proofs(
            args.subject, args.predicate, args.middle,
            args.form.upper(), args.modality,
            school=args.school, exact_modality=args.exact, max_results=args.limit,
        )
        lang = args.lang
        console.print(Panel(
            f"Hedef Netîce: {res['target']['rendered'][lang]}\n"
            f"Toplam Eşleşen: {res['total_matching']} (Şekl dağılımı: {res['by_figure_counts']})",
            title="Tahlîl-i Kıyâs (Tersine Burhân Sentezi)",
        ))
        tt = Table(title="En Düşük Yeterli Öncül Çiftleri (Ecved-i Delîl)")
        tt.add_column("Şekl"); tt.add_column("Darb"); tt.add_column("Suğrâ"); tt.add_column("Kübrâ"); tt.add_column("Netîce")
        for s in res["solutions"]:
            tt.add_row(str(s["figure"]), s["mood_name"], s["minor"]["rendered"][lang], s["major"]["rendered"][lang], s["conclusion"]["rendered"][lang])
        console.print(tt)
        return 0
    if args.command == "vahdet":
        presets = VahdetiSemaniyeEngine.get_presets()
        lang = args.lang
        if args.list:
            vt = Table(title="Vahdet-i Semâniye Hazır Misâlleri (8 Klasik Örnek)")
            vt.add_column("ID", style="cyan"); vt.add_column("Başlık")
            for p in presets:
                vt.add_row(p["id"], p[f"title_{lang}"])
            console.print(vt)
            return 0
        chosen = next((p for p in presets if p["id"] == args.preset), presets[0])
        out = VahdetiSemaniyeEngine.audit_contradiction(chosen["p1"], chosen["p2"])
        verdict = out[f"verdict_{lang}"]
        console.print(Panel(
            f"1) {chosen['p1'][f'text_{lang}']}\n2) {chosen['p2'][f'text_{lang}']}\n\n{verdict}",
            title=f"Vahdet-i Semâniye Denetimi ({chosen['id']})",
        ))
        return 0
    if args.command == "reduce":
        fig = Figure(args.figure)
        mf, mjf = Form(args.minor_form.upper()), Form(args.major_form.upper())
        if fig == Figure.FIRST:
            minor = Proposition.make(args.subject, args.middle, mf, args.minor_mod)
            major = Proposition.make(args.middle, args.predicate, mjf, args.major_mod)
        elif fig == Figure.SECOND:
            minor = Proposition.make(args.subject, args.middle, mf, args.minor_mod)
            major = Proposition.make(args.predicate, args.middle, mjf, args.major_mod)
        elif fig == Figure.THIRD:
            minor = Proposition.make(args.middle, args.subject, mf, args.minor_mod)
            major = Proposition.make(args.middle, args.predicate, mjf, args.major_mod)
        else:
            minor = Proposition.make(args.middle, args.subject, mf, args.minor_mod)
            major = Proposition.make(args.predicate, args.middle, mjf, args.major_mod)
        syl = Syllogism(fig, minor, major)
        lang = args.lang
        red = FigureReductionEngine(school=args.school).reduce_to_figure1(syl)
        comp = compare_syllogism_across_schools(syl)

        lines = [
            f"Şekl-{fig.value} · Darb: {red['mood_name']} · Mezheb: {args.school}",
            f"Suğrâ: {minor.render(lang)}",
            f"Kübrâ: {major.render(lang)}",
        ]
        if red["is_productive"]:
            lines.append(f"Tercih Edilen İrcâ Yolu: [bold cyan]{red['preferred_route']}[/]")
            dc = red["direct_conversion"]
            lines.append(f"1) Doğrudan Aks: {'✓ ' + dc['label'][lang] if dc.get('applicable') else '× ' + dc.get('reason', {}).get(lang, 'Yok')}")
            for st in dc.get("steps", []):
                lines.append(f"   - {st.get(lang, st.get('en', ''))}")
            kh = red["khulf"]
            lines.append(f"2) Burhân-ı Hulf: {'✓' if kh.get('applicable') else '× (' + str(kh.get('reason', '')) + ')'}")
            for st in kh.get("steps", []):
                lines.append(f"   - {st.get(lang, st.get('en', ''))}")
            ift = red["iftirad"]
            lines.append(f"3) Burhân-ı İftirâz: {'✓ (Şâhid: ' + str(ift.get('witness')) + ')' if ift.get('applicable') else '×'}")
        else:
            lines.append(f"Akîm ({red['fallacy_code']}): {red['failure_reason'][lang]}")
        console.print(Panel("\n".join(lines), title="Şekl-i Evvel'e İrcâ Analizi (İrcâ-i Eşkâl)"))

        stbl = Table(title="3 Tarihî Mantık Mezhebi Karşılaştırması")
        stbl.add_column("Mezheb"); stbl.add_column("Hüküm"); stbl.add_column("İspat Yolu"); stbl.add_column("Netîce / Fesâd")
        for sk in ("shamsiyya_gelenbevi", "qudama", "farabi_imkan"):
            sv = comp["verdicts"][sk]
            stbl.add_row(
                sv["school_label"][lang],
                "[green]MÜNTİC[/]" if sv["is_productive"] else f"[red]AKÎM ({sv['fallacy_code']})[/]",
                sv["proof_method"],
                sv["conclusion_rendered"][lang] if sv["conclusion_rendered"] else sv["failure_reason"][lang],
            )
        console.print(stbl)
        console.print(f"[dim]{comp['summary'][lang]}[/]")
        if args.dossier:
            out_p = Path(args.dossier)
            export_syllogism_html_dossier(syl, school=args.school, output_path=out_p)
            console.print(f"[green]HTML Akademik Rapor kaydedildi:[/] {out_p}")
        return 0
    if args.command == "art":
        lang = args.lang
        if args.mode == "countermodel":
            fig = Figure(args.figure)
            mf, mjf = Form(args.minor_form.upper()), Form(args.major_form.upper())
            if fig == Figure.FIRST:
                minor = Proposition.make(args.subject, args.middle, mf, args.minor_mod)
                major = Proposition.make(args.middle, args.predicate, mjf, args.major_mod)
            elif fig == Figure.SECOND:
                minor = Proposition.make(args.subject, args.middle, mf, args.minor_mod)
                major = Proposition.make(args.predicate, args.middle, mjf, args.major_mod)
            elif fig == Figure.THIRD:
                minor = Proposition.make(args.middle, args.subject, mf, args.minor_mod)
                major = Proposition.make(args.middle, args.predicate, mjf, args.major_mod)
            else:
                minor = Proposition.make(args.middle, args.subject, mf, args.minor_mod)
                major = Proposition.make(args.predicate, args.middle, mjf, args.major_mod)
            res = AvicennianCountermodelArtist.analyze_and_render(
                Syllogism(fig, minor, major), school=args.school, lang=lang
            )
            svg = res["svg"]
            console.print(Panel(
                f"Mod: [bold cyan]{res['mode']}[/] | Müntic mi: {res['is_productive']}\n"
                f"Açıklama: {res['explanation'][lang]}\n"
                f"Klasik Nakz: {res['classical_naqz'][lang]}",
                title="Mîzân & Şecere — Kripke / İbn Sînâ Karşı-Örnek",
            ))
        elif args.mode == "square":
            res = ModalOppositionPolygonArtist.render_svg(
                args.modality, subject=args.subject, predicate=args.predicate, lang=lang
            )
            svg = res["svg"]
            console.print(Panel(
                f"Cihet: {res['modality_label'][lang]} ({args.modality})\n"
                f"Aks(A): {res['corners']['A']['aks']['converse_tr']} | Aks(E): {res['corners']['E']['aks']['converse_tr']} | Aks(O): {res['corners']['O']['aks']['converse_tr']}",
                title="Muvâzehât / Tenâkuz Karesi SVG",
            ))
        else:
            presets = get_chain_presets()
            chosen = next((p for p in presets if p["id"] == args.preset), presets[0])
            premises = [Proposition.make(p["subject"], p["predicate"], p["form"], p["modality"]) for p in chosen["premises"]]
            t = chosen["target"]
            target = Proposition.make(t["subject"], t["predicate"], t["form"], t["modality"])
            chain_res = QiyasMurakkabProver(QiyasEngine(school=args.school)).prove(premises, target)
            svg = ProofTreeArtist.render_chain_svg(chain_res, lang=lang)
            console.print(Panel(
                f"Preset: {chosen['id']} | Hedef İsbât: {chain_res.found} | Adım: {len(chain_res.mawsul_steps)}",
                title="Şecere-i İstidlâl (Proof Tree SVG)",
            ))
        if args.out:
            out_p = Path(args.out)
            out_p.parent.mkdir(parents=True, exist_ok=True)
            out_p.write_text(svg, encoding="utf-8")
            console.print(f"[green]SVG kaydedildi:[/] {out_p}")
        return 0
    if args.command == "sharti":
        eng = IqtiraniShartiEngine()
        imm = ShartiyyatImmediateEngine()
        lang = args.lang
        if args.mode == "munfasilatayn":
            d1 = DisjunctiveHypothetical(("Sayı Çifttir", "Sayı Tektir"), Form.A, DisjunctionType.HAQIQIYYA, ConditionalRelation.LUZUMIYYA)
            d2 = DisjunctiveHypothetical(("not Sayı Tektir", "Sayı Asaldır"), Form.A, DisjunctionType.MANIAT_AL_KHULUWW, ConditionalRelation.LUZUMIYYA)
            out = eng.evaluate_munfasilatayn(d1, d2)
            body = f"1) {d1.render(lang)}\n2) {d2.render(lang)}\nHüküm: {out['conclusion']['rendered'][lang] if out['conclusion'] else 'AKÎM'}\n{out['explanation'][lang]}"
        elif args.mode == "mixed":
            c = ConditionalProposition("Bu Cisim İnsandır", "Bu Cisim Canlıdır", Form.A, ConditionalRelation.LUZUMIYYA)
            d = DisjunctiveHypothetical(("Bu Cisim Canlıdır", "Bu Cisim Taştır"), Form.A, DisjunctionType.MANIAT_AL_JAM, ConditionalRelation.LUZUMIYYA)
            out = eng.evaluate_muttasila_plus_munfasila(c, d)
            body = f"1) {c.render(lang)}\n2) {d.render(lang)}\nNetîce: {out['conclusion']['rendered'][lang] if out['conclusion'] else 'AKÎM'}\n{out['explanation'][lang]}"
        elif args.mode == "hamliyya":
            c = ConditionalProposition("Güneş doğmuştur", "Aydınlık mevcuttur", Form.A, ConditionalRelation.LUZUMIYYA)
            cat = Proposition.make("Aydınlık", "Hâdis", Form.A, "daruriyya_mutlaqa")
            out = eng.evaluate_hamliyya_muttasila(c, cat)
            body = f"1) {c.render(lang)}\n2) {cat.render(lang)}\nNetîce: {out['conclusion']['rendered'][lang] if out['conclusion'] else 'AKÎM'}\n{out['explanation'][lang]}"
        else:
            c = ConditionalProposition("Güneş doğmuştur", "Gündüz mevcuttur", Form.A, ConditionalRelation.LUZUMIYYA)
            naq = imm.contrapose_conditional(c)
            aks = imm.convert_conditional(c)
            body = f"Asıl: {c.render(lang)}\nAks-i Müstevî: {aks['converse']['rendered'][lang]}\nAks-i Nakîz: {naq['contrapositive']['rendered'][lang]}"
        console.print(Panel(body, title=f"Kemâl-i Şartiyyât ({args.mode})"))
        return 0
    if args.command == "qanun":
        qk = extract_ml_qanuns(min_support=args.min_support)
        qt = Table(title=f"14.400 Darbdan Çıkarılan Saf Mantık Kânûnları (Toplam={qk['total_extracted_qanuns']}, %100 Saf={qk['all_100pct_pure']})")
        qt.add_column("Şekl"); qt.add_column("Hüküm"); qt.add_column("Destek"); qt.add_column("Kānûn")
        rk = "rule_tr" if args.lang == "tr" else "rule_en"
        for fig_no in ("1", "2", "3", "4"):
            for r in qk["by_figure"][fig_no][:4]:
                qt.add_row(f"Şekl-{fig_no}", r["verdict"], str(r["support"]), r[rk])
        console.print(qt)
        if args.out:
            ml_rep = train_and_analyze()
            svg = MLAnalyticsArtist.render_feature_svg(ml_rep, lang=args.lang)
            Path(args.out).parent.mkdir(parents=True, exist_ok=True)
            Path(args.out).write_text(svg, encoding="utf-8")
            console.print(f"[green]Feature SVG kaydedildi:[/] {args.out}")
        return 0
    if args.command == "treatise":
        txt = args.text.strip()
        if not txt:
            chosen = next((p for p in TREATISE_PRESETS if p["id"] == args.preset), TREATISE_PRESETS[0])
            txt = chosen["text"]
        res = TreatiseAuditor(school=args.school).analyze(txt, lang=args.lang)
        lines = [
            f"Kip: [bold cyan]{res['mode']}[/] | Çözümlenen Kaziyye: {len(res['parsed_premises'])} | Müntic mi: {res['is_productive']}",
        ]
        if res.get("claim_audit"):
            ca = res["claim_audit"]
            lines.append(f"İddia Denetimi: [{ca['status']}] {ca[args.lang if args.lang in ('tr', 'en') else 'tr']}")
        if res["mugalata"]["findings"]:
            lines.append("Mugâlata: " + "; ".join(f["code"] for f in res["mugalata"]["findings"]))
        console.print(Panel("\n".join(lines), title="Risâle & Kelâm Argümanı Denetimi"))
        if args.out:
            Path(args.out).parent.mkdir(parents=True, exist_ok=True)
            Path(args.out).write_text(res["svg"], encoding="utf-8")
            console.print(f"[green]SVG kaydedildi:[/] {args.out}")
        return 0
    if args.command == "mudmar":
        chosen = next((p for p in ENTHYMEME_PRESETS if p["id"] == args.preset), ENTHYMEME_PRESETS[0])
        st = chosen["stated"]
        cn = chosen["conclusion"]
        stated = Proposition.make(st["subject"], st["predicate"], Form(st["form"]), st["modality"])
        conc = Proposition.make(cn["subject"], cn["predicate"], Form(cn["form"]), cn["modality"])
        res = MudmarEnthymemeEngine().reconstruct(stated, conc, school=args.school, lang=args.lang)
        lang = args.lang
        console.print(Panel(
            f"Verilen ({res['stated_role']}): {stated.render(lang)}\n"
            f"Matlûb (Netîce): {conc.render(lang)}\n"
            f"Özet: {res['summary'][lang]}",
            title=f"Kıyâs-ı Muzmar Rekonstrüksiyonu ({chosen['id']})",
        ))
        if args.out:
            Path(args.out).parent.mkdir(parents=True, exist_ok=True)
            Path(args.out).write_text(res["svg"], encoding="utf-8")
            console.print(f"[green]SVG kaydedildi:[/] {args.out}")
        return 0
    if args.command == "tamthil":
        chosen = next((p for p in TAMTHIL_PRESETS if p["id"] == args.preset), TAMTHIL_PRESETS[0])
        qw = [x.strip() for x in args.qawadih.split(",") if x.strip()] if args.qawadih else list(chosen["qawadih"])
        res = TamthilUsuliEngine().evaluate(
            chosen["asl"], chosen["far"], chosen["illa"], chosen["hukm"],
            illa_proven_by=chosen["illa_proven_by"], qawadih=qw, lang=args.lang,
        )
        lang = args.lang
        console.print(Panel(
            f"Asl: {res['asl']} | Fer‘: {res['far']} | İllet: {res['illa']} | Hüküm: {res['hukm']}\n"
            f"Statü: [bold cyan]{res['status']}[/] ({res['epistemic_level']})\n"
            f"{res['verdict'][lang]}",
            title=f"Kıyâs-ı Temsîlî & Kavâdih ({chosen['id']})",
        ))
        return 0
    if args.command == "hasr":
        res = HasriyyaExclusiveEngine().analyze(args.subject, args.predicate, kind=args.kind, modality=args.modality)
        lang = args.lang
        console.print(Panel(
            f"İbâre: {res['statement'][lang]}\n"
            f"Mantûk: {res['mantuq']['rendered'][lang]}\n"
            f"Mefhûm-ı Muhâlefet: {res['mafhum_mukhalafa']['rendered'][lang]}\n"
            f"Münfasıla Tenâkuz: {res['disjunctive_tanaqud'][lang]}\n"
            f"Hasrî Aks-i Müstevî: {res['upgraded_aks_mustawi']['exclusive_aks']['rendered'][lang]}",
            title=f"Kaziyye-i Hasriyye ({args.kind})",
        ))
        return 0
    if args.command == "compendium":
        out_path = Path(args.out) if args.out else None
        md = export_full_compendium_markdown(out_path)
        console.print(Panel(f"Compendium generated successfully ({len(md)} chars, {md.count(chr(10)) + 1} lines).", title="Muwajjahāt Compendium"))
        return 0
    if args.command == "serve":
        import threading
        import webbrowser
        import uvicorn
        from muwajjahat_machine.web.app import app as fastapi_app

        url = f"http://{args.host}:{args.port}/"
        console.print(Panel(f"Muwajjahāt / Müveccehât Makinesi Web Arayüzü: [bold cyan]{url}[/bold cyan]\nDurdurmak için Ctrl+C tuşlayın.", title="Canlı Sunucu"))
        if getattr(args, "open", False):
            t = threading.Timer(1.5, webbrowser.open, args=(url,))
            t.daemon = True
            t.start()
        uvicorn.run(fastapi_app, host=args.host, port=args.port, reload=False)
        return 0
    return _cmd_repl(console)
