"""Top-level orchestration: raw text in, a TrustReport out."""

from __future__ import annotations

from trustlens.citations import find_citations
from trustlens.claims import classify
from trustlens.score import SentenceAnalysis, TrustReport, build_report
from trustlens.segment import segment
from trustlens.signals import detect


def analyze(text: str) -> TrustReport:
    """Analyse a document and return its transparency report."""
    analyses: list[SentenceAnalysis] = []
    for sentence in segment(text):
        claim = classify(sentence.text)
        analyses.append(
            SentenceAnalysis(
                text=sentence.text,
                index=sentence.index,
                is_heading=sentence.is_heading,
                is_claim=claim.is_claim,
                claim_signals=claim.signals,
                citations=find_citations(sentence.text),
                flags=detect(sentence.text),
            )
        )
    return build_report(analyses)
