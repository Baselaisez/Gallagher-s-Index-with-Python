"""Naḥw (syntax).

The reader carries the syntax engines (ʿāmil–maʿmūl, iʿrāb, taʿalluq, the nominal/verbal sentence). Each gains a typed interpreter here,
held to the page token by token, as ``sarf`` was for derivation. The first two (v371-P, round 3):

* :mod:`.case` — ``CaseEngine.claim``: the case a word's place settles, from the analyzer's rows;
* :mod:`.sign` — ``SignEngine.classify``: the row of the sign table a written word declines by.

The engines they consult that are not twinned yet answer through an oracle (see each module). The check «v371-P — the case engine's twins
agree» (tools/case_agree.py) compares both with the page on every token of the shelf.

The third (v371-Q):

* :mod:`.qawaid` — the Qawāʿid checker: ``QawaidEngine.audit`` with ``Qawaid368`` (the extra checks, the review's excuses) and
  ``Qawaid371`` (the checks from the new feeders), one class per rule behind ``QawaidChecker``; it reads the case twin's claims and the
  sign twin's classes, and the engines with no twin through one interface (``qawaid.engines.Engines``). The check «v371-Q — the Qawāʿid
  checker's twins agree» (tools/qawaid_agree.py) compares the two ledgers line for line on every sentence of the shelf.

The fourth (v372-ENG):

* :mod:`.decision` — the vowelling decision's CONTRACT («one sentence, one decision»: ``DecisionKeeper``) and its typed answer; one
  reading of a sentence — the body of ``DabtEngine.decide`` — is not ported, the page's own readings are replayed;
* :mod:`.nasikh` — ``NasikhGate``: kāna's family, deficient or complete — the first judge inside the reading, whole, with no oracle (the
  same class the fifth round's reading gates use, with the three complete frames of ``NasikhGate.tamm372``).

The check «v372-ENG — the decision's twins agree» (tools/decide_agree.py) compares both with the page.

The fifth (v372-OOP) — the reading gates the checker and the case twin consult, and the transitivity ledger:

* :mod:`.idafa`   ``IdafaEngine.chain`` / ``notChain334`` / ``hasAl`` / ``isDefinite`` — the iḍāfa chain read off the rows;
* :mod:`.shart`   ``ShartEngine.read`` and ``Murib._shart`` — the conditional frame;
* :mod:`.taqdim`  ``TaqdimEngine.read`` — the fronting at the head of a sentence;
* :mod:`.nasikh`  ``NasikhGate`` — kāna and her sisters, and whether the sister works (the decision's gate above);
* :mod:`.nida`    ``NidaEngine`` — the vocative, tarkhīm and nudba;
* :mod:`.zarf`    ``TaalluqEngine``'s ẓarf reading (``zarfBase328``, ``endVowel328``, ``timeZarf328``);
* :mod:`.amil`    ``AmilEngine380`` — the governor of a word, read from the clause of its iʿrāb line that is about the word itself;
* :mod:`.lazim`   ``LazimEngine`` — transitivity mined from the shelf's own iʿrāb lines, and the lāzim patterns.

They consult the engines with no twin through :mod:`.oracle` (five questions); their tables are :mod:`.gate_tables`, generated from the
page; :mod:`.text` holds the page's string idioms. ``qawaid.GateEngines`` serves the checker's questions from them. The check «v372-OOP —
the reading gates' twins agree» (tools/gates_agree372.py) compares every answer on every sentence of the shelf.
"""
