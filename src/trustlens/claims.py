"""Heuristic factual-claim detection.

Decides whether a sentence makes a checkable factual assertion (the kind of
statement that *should* carry a source) versus an opinion, question, heading, or
filler. Heuristic and transparent on purpose -- every decision comes with the
signals that triggered it, so a reader can judge the judgement.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from trustlens.lexicons import ASSERTION_VERBS

_NUMBER = re.compile(r"\b\d+(?:[.,]\d+)?%?\b")
_COMPARATIVE = re.compile(
    r"\b(\w+er than|more than|less than|fewer than|greater than|most|best|worst|"
    r"largest|smallest|highest|lowest|leading)\b"
)
_QUANTIFIER = re.compile(r"\b(all|most|many|few|several|majority|every|none|percent)\b")
_PROPER_NOUN = re.compile(r"\b[A-Z][a-z]{2,}\b")
_WORD = re.compile(r"[a-z]+")


@dataclass(frozen=True)
class ClaimResult:
    is_claim: bool
    signals: list[str] = field(default_factory=list)


def classify(text: str) -> ClaimResult:
    text = text.strip()
    words = text.split()
    if text.endswith("?"):
        return ClaimResult(False, ["question"])
    if len(words) < 4:
        return ClaimResult(False, ["too_short"])

    lower = text.lower()
    tokens = set(_WORD.findall(lower))
    signals: list[str] = []
    if _NUMBER.search(text):
        signals.append("number")
    if tokens & ASSERTION_VERBS:
        signals.append("assertion_verb")
    if _COMPARATIVE.search(lower):
        signals.append("comparative")
    if _QUANTIFIER.search(lower):
        signals.append("quantifier")
    # Proper noun anywhere after the first word (first word is capitalised anyway).
    if _PROPER_NOUN.search(" ".join(words[1:])):
        signals.append("named_entity")

    strong = {"number", "comparative", "quantifier"}
    is_claim = bool(strong & set(signals)) or (
        "assertion_verb" in signals and "named_entity" in signals
    )
    return ClaimResult(is_claim, signals)
