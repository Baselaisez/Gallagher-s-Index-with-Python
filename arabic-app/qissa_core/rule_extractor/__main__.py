"""The rule extractor at the command line (v373-RULE).

  python3 -m qissa_core.rule_extractor feed --book ID [--source research/sources/X.txt --title "…"] [--reuse] [--write]
        read a source → records → the shelf's ledgers → the engines' answers to the book's own examples → its ledger. A new source is
        fed with this one command: --source (+ --title) needs no line in qissa_core/data/rule_feeds.json.
  python3 -m qissa_core.rule_extractor records --book ID [--out FILE.jsonl]     the records alone (no browser)
  python3 -m qissa_core.rule_extractor evaluate [--book ID …]                    recall against the hand-built ledgers
  python3 -m qissa_core.rule_extractor order --book ID [--book ID …] [--reuse]   research/rule-extractor/work-order.md
NODE_PATH and CHROMIUM_PATH as for the smoke suite (feed, order).
"""

from __future__ import annotations

import argparse
import json
import sys
import tempfile
from pathlib import Path

from .books import Book, books
from .evaluate import kinds
from .extractor import Feed
from .feed import SourceFeed, work_order_md

ROOT = Path(__file__).resolve().parents[2]


def book_of(a: argparse.Namespace, bid: str) -> Book:
    if getattr(a, "source", None):
        src = Path(a.source)
        rel = str(src.resolve().relative_to(ROOT)) if src.is_absolute() or src.exists() and not str(a.source).startswith("research/") else a.source
        return Book(bid, a.title or bid, [Feed(rel)], lang=a.lang)
    try:
        return books()[bid]
    except KeyError:
        sys.exit("no book «%s» in rule_feeds.json: pass --source" % bid)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=("feed", "records", "evaluate", "order"))
    ap.add_argument("--book", action="append", default=[])
    ap.add_argument("--source")
    ap.add_argument("--title")
    ap.add_argument("--lang", default="ar", choices=("ar", "tr"))
    ap.add_argument("--out")
    ap.add_argument("--reuse", action="store_true", help="the last answers of the page, when the probes are the same")
    ap.add_argument("--write", action="store_true", help="write content/rules/coverage_<book>.json")
    ap.add_argument("--cache", default=str(Path(tempfile.gettempdir()) / "qissa-rule-extractor"))
    a = ap.parse_args()
    cache = Path(a.cache)
    if a.cmd == "evaluate":
        for bid in a.book or [k for k, b in books().items() if b.ledger]:
            f = SourceFeed(books()[bid], cache, quran=False).read()
            q = f.recall()
            print("%-10s %-9s %d statements, %d rules %s\n           recall %d / %d = %.1f %% (in one record %.1f %%)" % (bid, f.book.role, len(f.records), sum(r.is_rule for r in f.records), kinds(f.records), q.found, q.entries, 100 * q.rate(), 100 * q.single / q.entries))
        return
    if not a.book:
        ap.error("--book")
    if a.cmd == "records":
        f = SourceFeed(book_of(a, a.book[0]), cache).read()
        out = open(a.out, "w", encoding="utf-8") if a.out else sys.stdout
        for r in f.records:
            out.write(json.dumps(r.as_json(), ensure_ascii=False) + "\n")
        print(len(f.records), kinds(f.records), file=sys.stderr)
        return
    feeds = [SourceFeed(book_of(a, b), cache).read().match().ask(a.reuse) for b in a.book]
    if a.cmd == "order":
        p = Path(a.out) if a.out else ROOT / "research/rule-extractor/work-order.md"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(work_order_md(feeds), encoding="utf-8")
        print("→", p)
        return
    for f in feeds:
        led = f.ledger()
        print(f.book.id, json.dumps(led["counts"], ensure_ascii=False), "new", sum(1 for k, (s, _) in f.joined.items() if s == "new"), "of", len(f.joined))
        if a.write:
            p = ROOT / ("content/rules/coverage_%s.json" % f.book.id)
            if p.exists() and "rule_extractor" not in json.loads(p.read_text(encoding="utf-8")).get("built_by", ""):
                sys.exit("%s is a hand-built ledger: not overwritten" % p.name)
            head = {k: v for k, v in led.items() if k != "entries"}
            p.write_text(json.dumps(head, ensure_ascii=False, indent=1)[:-2] + ',\n "entries": [\n' + ",\n".join(json.dumps(e, ensure_ascii=False) for e in led["entries"]) + "\n]}\n", encoding="utf-8")
            print("→", p.relative_to(ROOT), p.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
