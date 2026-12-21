"""The Qawāʿid checker (مُصَحِّحُ الْقَوَاعِدِ) — the typed twin of the page's ``QawaidEngine`` / ``Qawaid368`` / ``Qawaid371`` (v371-Q).

The page names the naḥw rules a sentence must keep, reads ``CaseEngine``'s claims against them and writes a ledger; a review withdraws an
alarm a cited rule of the books answers; extra checks catch the wrong sentences the audit let pass. Here the same, rule by rule:

* :mod:`.model`     the typed inputs and outputs — ``Word``, ``Sentence``, ``CaseClaim``, ``Finding``, ``Verdict``, ``Audit``;
* :mod:`.engines`   the one door to the other engines — the ``Engines`` protocol, ``RecordedEngines`` (twins + the page's record),
  ``GivenEngines`` (answers held in memory);
* :mod:`.base`      the kinds of rule — ``Check``, ``ExtraCheck``, ``FeederCheck``, ``Excuse`` — and ``Citation``;
* :mod:`.checks`    the 20 rules of the base audit;  :mod:`.extras` the 5 extra checks;  :mod:`.excuses` the 51 excuses;
  :mod:`.feeders`   the 4 checks from Mughnī and the Lāmiyya;
* :mod:`.registry`  ``Registry`` — the checker built from the rules, in the page's order;
* :mod:`.checker`   ``QawaidChecker.audit(sentence, engines)``.

Held to the page by «v371-Q — the Qawāʿid checker's twins agree» (tools/qawaid_page371.js → tools/qawaid_agree.py): every authored
sentence of the shelf, every seed and every control, ledger line for ledger line.
"""

from .base import Check, Citation, Clause, Excuse, ExtraCheck, FeederCheck, Rule, clause
from .checker import QawaidChecker
from .engines import (Decision, EngineError, Engines, Frame, Fronting, GateEngines, GivenEngines, LexEntry, NidaVerdict, OracleMiss, RecordedEngines, SignClass,
                      ZarfBase, sentence_of)
from .model import Audit, CaseClaim, Cell, Construct, Finding, RuleVerdict, Sentence, Verdict, Word
from .reading import Reading
from .registry import Registry

__all__ = ["Audit", "CaseClaim", "Cell", "Check", "Citation", "Clause", "Construct", "Decision", "EngineError", "Engines", "Excuse", "ExtraCheck",
           "FeederCheck", "Finding", "Frame", "Fronting", "GateEngines", "GivenEngines", "LexEntry", "NidaVerdict", "OracleMiss", "QawaidChecker", "Reading", "RecordedEngines",
           "Registry", "Rule", "RuleVerdict", "Sentence", "SignClass", "Verdict", "Word", "ZarfBase", "clause", "sentence_of"]
