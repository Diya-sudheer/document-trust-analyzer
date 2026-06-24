"""Red-flag (and green-flag) language detection.

Scans text for the lexicon-defined signals: overclaiming, vague attribution
("weasel words"), emotionally loaded language, and calibrated hedging. Returns
exactly which terms matched so the report can show its work.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from trustlens.lexicons import HEDGES, LOADED, OVERCLAIM, WEASEL

_WORD = re.compile(r"[a-z0-9%]+")


def find_terms(text: str, lexicon: set[str]) -> list[str]:
    """Return the lexicon entries present in ``text`` (single words or phrases)."""
    lower = text.lower()
    tokens: set[str] | None = None
    found: list[str] = []
    for entry in lexicon:
        if " " in entry:
            if re.search(r"\b" + re.escape(entry) + r"\b", lower):
                found.append(entry)
        else:
            if tokens is None:
                tokens = set(_WORD.findall(lower))
            if entry in tokens:
                found.append(entry)
    return sorted(found)


@dataclass(frozen=True)
class Flags:
    overclaim: list[str] = field(default_factory=list)
    weasel: list[str] = field(default_factory=list)
    loaded: list[str] = field(default_factory=list)
    hedge: list[str] = field(default_factory=list)

    @property
    def has_red_flag(self) -> bool:
        return bool(self.overclaim or self.weasel or self.loaded)


def detect(text: str) -> Flags:
    return Flags(
        overclaim=find_terms(text, OVERCLAIM),
        weasel=find_terms(text, WEASEL),
        loaded=find_terms(text, LOADED),
        hedge=find_terms(text, HEDGES),
    )
