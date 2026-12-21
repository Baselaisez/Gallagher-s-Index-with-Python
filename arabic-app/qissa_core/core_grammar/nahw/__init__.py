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
* :mod:`.nasikh` — ``NasikhGate``: kāna's family, deficient or complete — the first judge inside the reading, whole, with no oracle.

The check «v372-ENG — the decision's twins agree» (tools/decide_agree.py) compares both with the page.
"""
