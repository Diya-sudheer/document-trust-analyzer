"""Detect evidence/citations in text.

Recognises explicit sources (links, DOIs), academic-style references, and
attribution phrases. Used to tell whether a claim is *backed by something* a
reader could check.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from urllib.parse import urlparse

_URL = re.compile(r"https?://[^\s)\]>]+")
_DOI = re.compile(r"\b10\.\d{4,9}/[-._;()/:A-Za-z0-9]+", re.IGNORECASE)
_NUM_REF = re.compile(r"\[\d{1,3}\]")
_PAREN_CITE = re.compile(
    r"\(\s*[A-Z][A-Za-z.'’-]+"
    r"(?:\s+et al\.?|\s+(?:and|&)\s+[A-Z][A-Za-z.'’-]+)?"
    r",?\s+\d{4}[a-z]?\s*\)"
)
_ATTRIBUTION = re.compile(
    r"\b(according to|per the|cited in|as reported by|source:|reference:)\b", re.IGNORECASE
)


@dataclass(frozen=True)
class Citation:
    kind: str  # url | doi | numeric_ref | parenthetical | attribution
    text: str


def find_citations(text: str) -> list[Citation]:
    found: list[Citation] = []
    for pattern, kind in (
        (_URL, "url"),
        (_DOI, "doi"),
        (_NUM_REF, "numeric_ref"),
        (_PAREN_CITE, "parenthetical"),
        (_ATTRIBUTION, "attribution"),
    ):
        for match in pattern.finditer(text):
            found.append(Citation(kind, match.group(0)))
    return found


def has_citation(text: str) -> bool:
    return bool(find_citations(text))


def domain_of(url: str) -> str | None:
    """Return the bare domain of a URL citation, for source-diversity counting."""
    netloc = urlparse(url).netloc.lower()
    return netloc[4:] if netloc.startswith("www.") else netloc or None
