"""One command from a source file to a ledger and a work order (v373-RULE).

:class:`SourceFeed` reads the source, matches every rule record to the shelf's ledgers, asks the engines the book's own examples through
the page (``tools/ledger/rule_prove.js``), and writes

* ``content/rules/coverage_<book>.json`` — the ledger, in the shape of the hand-built ones (id, line, page, section, ar, kind, status …);
* ``research/rule-extractor/<book>.md`` — what the engines miss, ranked.

Statuses: applied (every probe passes) · applied-offered · open (a probe fails: ``warn``, with the engine's words) · joined (another ledger
holds the rule; it keeps that entry's status in ``joined``) · unprobed (a rule with no example a probe can ask) · raw.
"""

from __future__ import annotations

import json
import subprocess
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from .books import Book
from .evaluate import kinds, recall
from .extractor import RuleExtractor
from .match import LedgerIndex, engines
from .probes import Probe, ProbeBuilder
from .record import RuleRecord
from .split import half
from .turkish import TurkishExtractor
from .vocabulary import Vocabulary

ROOT = Path(__file__).resolve().parents[2]
RUNNER = ROOT / "tools/ledger/rule_prove.js"
#: the work order's order: what the engines rule on first
FIRST = {"sarf": 0, "nahw": 1, None: 2}
KEEP = ("line", "page", "section", "ar", "kind", "kinds", "term", "topics", "science", "rulings", "conditions", "exceptions", "only", "reasons", "schools", "examples", "shawahid", "origins", "named", "why_raw")


class SourceFeed:
    def __init__(self, book: Book, cache: Path, quran: bool = True) -> None:
        self.book = book
        self.cache = cache
        self.voc = Vocabulary.load()
        index = locked = None
        if quran:
            from .shawahid import locked_hit, quran_index
            index, locked = quran_index(), locked_hit
        self.extractor = (TurkishExtractor if book.lang == "tr" else RuleExtractor)(self.voc, index=index)
        self.builder = ProbeBuilder(self.voc, index, locked)
        self.records: List[RuleRecord] = []
        self.probes: List[Probe] = []
        self.answers: List[Dict[str, Any]] = []
        self.joined: Dict[str, Tuple[str, Any]] = {}

    def read(self) -> "SourceFeed":
        for f in self.book.feeds:
            self.records += self.extractor.file(f, self.book.id)
        seen: Counter = Counter()
        for r in self.records:                      # two files of one book may share a line number
            seen[r.id] += 1
            if seen[r.id] > 1:
                r.id += "~%d" % seen[r.id]
        self.probes = self.builder.build(self.records)
        return self

    def match(self, names: Optional[List[str]] = None) -> "SourceFeed":
        ix = LedgerIndex(self.voc, names) if names else LedgerIndex(self.voc)
        self.joined = {r.id: ix.match(r) for r in self.records if r.is_rule}
        return self

    def ask(self, reuse: bool = False) -> "SourceFeed":
        self.cache.mkdir(parents=True, exist_ok=True)
        a, b = self.cache / (self.book.id + ".probes.json"), self.cache / (self.book.id + ".answers.json")
        ask = [p.as_json() for p in self.probes]
        if not (reuse and b.exists() and a.exists() and json.loads(a.read_text(encoding="utf-8")) == ask):
            a.write_text(json.dumps(ask, ensure_ascii=False), encoding="utf-8")
            subprocess.run(["node", str(RUNNER), str(a), str(b)], check=True)
        self.answers = json.loads(b.read_text(encoding="utf-8"))
        return self

    # ── the ledger
    def ledger(self) -> Dict[str, Any]:
        by: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        for p, o in zip(self.probes, self.answers):
            by[p.rec].append({**{k: v for k, v in p.as_json().items() if k != "rec"}, "ok": o["ok"], "got": str(o.get("got"))[:200],
                              **({"silent": True} if o.get("silent") else {}), **({"offered": True} if o.get("offered") else {})})
        rows = []
        for r in self.records:
            j = r.as_json()
            if not r.is_rule:               # a raw statement is named by its place: the text is the source's, the command gives it again
                rows.append({"id": r.id, "line": r.line, **({"page": r.page} if r.page else {}), "kind": "raw", "status": "raw", "why_raw": r.why_raw})
                continue
            e: Dict[str, Any] = {"id": r.id, **{k: j[k] for k in KEEP if k in j}}
            state, entry = self.joined.get(r.id, ("new", None))
            if entry:
                e["joined"] = {"book": entry.book, "id": entry.id, "status": entry.status, "as": state}
            ps = by.get(r.id)
            strong = [p for p in ps or [] if p.get("strong") or p["t"] in ("tasgir", "nisba")]
            if ps:
                e["probes"] = ps
            judged = strong or ps or []
            if judged and all(p["ok"] for p in judged):
                e["status"] = "applied"
                if any(p.get("offered") for p in judged):
                    e["offered"] = True
            elif judged:
                e["status"], e["warn"] = "open", True
            elif entry:
                e["status"] = "joined"
            else:
                e["status"] = "unprobed"
            rows.append(e)
        c = Counter(e["status"] for e in rows)
        c.update("probes ok" if p["ok"] else "probes fail" for v in by.values() for p in v)
        halves: Dict[str, List[int]] = {"dev": [0, 0], "held": [0, 0]}
        for p, o in zip(self.probes, self.answers):       # split.py: the dev half may be read, the held half is only counted
            h = halves[half(p.as_json())]
            h[0] += bool(o["ok"])
            h[1] += 1
        return {"book": self.book.title, "source_files": [f.path for f in self.book.feeds], "built_by": "python3 -m qissa_core.rule_extractor feed --book %s" % self.book.id,
                "about": __doc__.split("\n\n", 1)[1].strip(), "review": "extracted by rule; not read by a teacher",
                "counts": dict(sorted(c.items())), "probes": {k: {"right": v[0], "asked": v[1]} for k, v in halves.items()}, "kinds": kinds(self.records), "entries": rows}

    # ── the work order
    def work_order(self) -> List[Dict[str, Any]]:
        """The failing probes, a family (concept · kind of question) a line, the heaviest first inside its science."""
        eng = engines()
        fam: Dict[Tuple[str, str], Dict[str, Any]] = {}
        rec = {r.id: r for r in self.records}
        for p, o in zip(self.probes, self.answers):
            r = rec[p.rec]
            tid = {"tasgir": "tasghir", "nisba": "nasab", "ilal": "ilal"}.get(p.t) or (r.term or {}).get("id") or "?"
            f = fam.setdefault((tid, p.t), {"concept": tid, "t": p.t, "science": self.voc.concepts[tid].sci if tid in self.voc.concepts else None, "engine": eng.get(tid), "ok": 0, "fail": [], "weight": 0.0})
            if o["ok"]:
                f["ok"] += 1
                continue
            f["weight"] += 3 if p.strong else 1 if p.t in ("tasgir", "nisba") else 0.5
            f["fail"].append({"rec": p.rec, "line": r.line, "page": r.page, "w": p.w, "s": p.s, "want": p.want, "got": o.get("got"), "silent": bool(o.get("silent")), "strong": p.strong, "ar": r.ar})
        return sorted((f for f in fam.values() if f["fail"]), key=lambda f: (FIRST.get(f["science"], 2), -f["weight"]))

    def recall(self) -> Optional[Any]:
        if not self.book.ledger:
            return None
        return recall(json.loads((ROOT / self.book.ledger).read_text(encoding="utf-8"))["entries"], self.records)


def work_order_md(feeds: List[SourceFeed], top: int = 6) -> str:
    """The ranked list as a page to read."""
    out = ["# The engines' work order — from the books' own examples (v373-RULE)", "",
           "Written by `python3 -m qissa_core.rule_extractor order`. Every line is a rule family (a concept of the books × a kind of question): the engine that answers for it, how many of the books' own examples it answers and how many it fails, and the failures with the source line. ṣarf first, then iʿrāb; inside a science by weight (3 a probe where the book itself names the word's office, the origin or the form · 1 a pair read off its shape · ½ a ruling's example with no word named: read those before believing them — the example may illustrate something else).", ""]
    head = ROOT / "research/rule-extractor/order-head.md"      # the failures read by hand, kept when the list is made again
    if head.exists():
        out += [head.read_text(encoding="utf-8").rstrip(), "", "## The machine's list", ""]
    fams: Dict[Tuple[str, str], Dict[str, Any]] = {}
    for f in feeds:
        for x in f.work_order():
            y = fams.setdefault((x["concept"], x["t"]), {**x, "fail": [], "ok": 0, "weight": 0.0})
            y["fail"] += [{**z, "book": f.book.id} for z in x["fail"]]
            y["weight"] += x["weight"]
        ok = Counter()
        rec = {r.id: r for r in f.records}
        for p, o in zip(f.probes, f.answers):
            if o["ok"]:
                ok[({"tasgir": "tasghir", "nisba": "nasab", "ilal": "ilal"}.get(p.t) or (rec[p.rec].term or {}).get("id") or "?", p.t)] += 1
        for k, n in ok.items():
            if k in fams:
                fams[k]["ok"] += n
    rows = sorted(fams.values(), key=lambda f: (FIRST.get(f["science"], 2), -f["weight"]))
    out += ["| # | concept | question | engine | passes | fails | weight |", "|---:|---|---|---|---:|---:|---:|"]
    out += ["| %d | %s | %s | %s | %d | %d | %g |" % (i, f["concept"], f["t"], f["engine"] or "—", f["ok"], len(f["fail"]), f["weight"]) for i, f in enumerate(rows, 1)]
    for i, f in enumerate(rows, 1):
        out += ["", "## %d. %s · %s — %d fail" % (i, f["concept"], f["t"], len(f["fail"]))]
        for z in sorted(f["fail"], key=lambda z: not z["strong"])[:top]:
            q = "«%s» → «%s»" % (z["s"], z["w"]) if f["t"] == "ilal" else "«%s» → «%s»" % (z["w"], z["want"]) if f["t"] in ("tasgir", "nisba") else "«%s»%s" % (z["s"], " · «%s»" % z["w"] if z["w"] else "")
            out.append("- %s l. %s%s: %s — engine: %s%s" % (z["book"], z["line"], " (p. %s)" % z["page"] if z["page"] else "", q, "silent: " if z["silent"] else "", str(z["got"])[:150]))
        if len(f["fail"]) > top:
            out.append("- … %d more in the ledgers" % (len(f["fail"]) - top))
    return "\n".join(out) + "\n"
