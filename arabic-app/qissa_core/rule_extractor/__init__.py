"""The rule extractor (v373-RULE): any grammar or ṣarf text of ``research/sources`` → structured rule records, by rule.

``python3 -m qissa_core.rule_extractor feed <source file> --book <id>`` — see :mod:`qissa_core.rule_extractor.__main__`.
"""

from .extractor import Feed, RuleExtractor
from .record import KINDS, SCHEMA, RuleRecord
from .vocabulary import Vocabulary

__all__ = ["Feed", "KINDS", "RuleExtractor", "RuleRecord", "SCHEMA", "Vocabulary"]
