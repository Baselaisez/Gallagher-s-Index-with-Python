#!/usr/bin/env python3
"""v365-N (tag jana365) — al-Janā al-dānī as a FEEDER: content/rules/coverage_jana.json.

(v368-M) The ledger is now built TOGETHER with Mughnī al-labīb's, in one page session, by tools/ledger/harf_ledger.py — same ids, same
row shape, the same 60 hand probes (tools/ledger/jana_probes.json, 79 since v368-M) and, new, every sense with a prose example or an āya
of the book's own typed as printed; the status «by sense» is new (tools/ledger/harf_probes.py). This file keeps the old command:

  python3 -I tools/ledger/jana_ledger.py [--no-prove]
"""
import os, subprocess, sys
subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "harf_ledger.py")] + sys.argv[1:], check=True)
