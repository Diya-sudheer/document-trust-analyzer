"""Combine per-sentence signals into an explainable transparency score.

The score is a transparent linear model, not a black box: it starts from a
neutral base, rewards claims that carry checkable sources, and penalises vague
attribution, overclaiming, and loaded language. Every report exposes the exact
contribution of each component.
"""

from __future__ import annotations

from dataclasses import dataclass

from trustlens.citations import Citation, domain_of
from trustlens.signals import Flags

BASE = 45.0
COVERAGE_WEIGHT = 40.0
# (penalty per flagged sentence, maximum total penalty). Caps are high enough
# that persistent hype meaningfully drags the score down rather than being
# swamped by citation coverage.
PENALTIES = {
    "weasel": (5.0, 25.0),
    "overclaim": (4.0, 20.0),
    "loaded": (4.0, 16.0),
}


@dataclass(frozen=True)
class SentenceAnalysis:
    text: str
    index: int
    is_heading: bool
    is_claim: bool
    claim_signals: list[str]
    citations: list[Citation]
    flags: Flags

    @property
    def unsupported_claim(self) -> bool:
        return self.is_claim and not self.is_heading and not self.citations


@dataclass(frozen=True)
class TrustReport:
    sentences: list[SentenceAnalysis]
    score: int
    grade: str
    breakdown: list[tuple[str, float]]
    stats: dict

    @property
    def unsupported_claims(self) -> list[SentenceAnalysis]:
        return [s for s in self.sentences if s.unsupported_claim]

    @property
    def flagged(self) -> list[SentenceAnalysis]:
        return [s for s in self.sentences if s.flags.has_red_flag]


def _grade(score: int) -> str:
    if score >= 80:
        return "A - transparent"
    if score >= 65:
        return "B - mostly transparent"
    if score >= 50:
        return "C - mixed"
    if score >= 35:
        return "D - low transparency"
    return "F - opaque"


def build_report(sentences: list[SentenceAnalysis]) -> TrustReport:
    claims = [s for s in sentences if s.is_claim and not s.is_heading]
    sourced = [s for s in claims if s.citations]
    coverage = len(sourced) / len(claims) if claims else 1.0

    citations = [c for s in sentences for c in s.citations]
    domains = {domain_of(c.text) for c in citations if c.kind == "url"}
    domains.discard(None)

    counts = {
        "weasel": sum(1 for s in sentences if s.flags.weasel),
        "overclaim": sum(1 for s in sentences if s.flags.overclaim),
        "loaded": sum(1 for s in sentences if s.flags.loaded),
    }

    breakdown: list[tuple[str, float]] = [
        ("Base", BASE),
        ("Citation coverage", round(COVERAGE_WEIGHT * coverage, 1)),
    ]
    labels = {"weasel": "Vague attribution", "overclaim": "Overclaiming", "loaded": "Loaded language"}
    penalty_total = 0.0
    for key, count in counts.items():
        per, cap = PENALTIES[key]
        value = -min(per * count, cap)
        if value:
            breakdown.append((labels[key], round(value, 1)))
        penalty_total += value

    raw = BASE + COVERAGE_WEIGHT * coverage + penalty_total
    score = int(round(max(0.0, min(100.0, raw))))

    stats = {
        "sentences": len(sentences),
        "claims": len(claims),
        "sourced_claims": len(sourced),
        "citation_coverage": round(coverage, 3),
        "citations": len(citations),
        "unique_domains": len(domains),
        "overclaim_sentences": counts["overclaim"],
        "weasel_sentences": counts["weasel"],
        "loaded_sentences": counts["loaded"],
        "hedge_sentences": sum(1 for s in sentences if s.flags.hedge),
    }
    return TrustReport(sentences, score, _grade(score), breakdown, stats)
