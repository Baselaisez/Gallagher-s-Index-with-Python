"""Naḥw (syntax).

The reader carries the syntax engines (ʿāmil–maʿmūl, iʿrāb, taʿalluq, the nominal/verbal sentence). Each gains a typed interpreter here,
held to the page token by token, as ``sarf`` was for derivation. The first two (v371-P, round 3):

* :mod:`.case` — ``CaseEngine.claim``: the case a word's place settles, from the analyzer's rows;
* :mod:`.sign` — ``SignEngine.classify``: the row of the sign table a written word declines by.

The engines they consult that are not twinned yet answer through an oracle (see each module). The check «v371-P — the case engine's twins
agree» (tools/case_agree.py) compares both with the page on every token of the shelf.
"""
