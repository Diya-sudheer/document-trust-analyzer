"""Render a TrustReport as a Markdown report or a short console summary."""

from __future__ import annotations

from trustlens.score import SentenceAnalysis, TrustReport


def _quote(text: str, limit: int = 160) -> str:
    text = text.strip()
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def _flag_desc(sentence: SentenceAnalysis) -> str:
    parts = []
    if sentence.flags.overclaim:
        parts.append(f"overclaim: {', '.join(sentence.flags.overclaim)}")
    if sentence.flags.weasel:
        parts.append(f"vague: {', '.join(sentence.flags.weasel)}")
    if sentence.flags.loaded:
        parts.append(f"loaded: {', '.join(sentence.flags.loaded)}")
    return "; ".join(parts)


def to_summary(report: TrustReport) -> str:
    s = report.stats
    lines = [
        f"Transparency score: {report.score}/100  ({report.grade})",
        f"  sentences={s['sentences']}  claims={s['claims']}  "
        f"sourced={s['sourced_claims']}  coverage={s['citation_coverage']:.0%}",
        f"  citations={s['citations']} ({s['unique_domains']} domains)  "
        f"weasel={s['weasel_sentences']}  overclaim={s['overclaim_sentences']}  "
        f"loaded={s['loaded_sentences']}",
        f"  unsupported claims: {len(report.unsupported_claims)}",
    ]
    return "\n".join(lines)


def to_markdown(report: TrustReport) -> str:
    s = report.stats
    breakdown = "\n".join(f"| {label} | {value:+.1f} |" for label, value in report.breakdown)

    unsupported = "\n".join(
        f"- _{_quote(sent.text)}_  \n  signals: {', '.join(sent.claim_signals)}"
        for sent in report.unsupported_claims[:8]
    ) or "- None — every detected claim carries a citation."

    flagged = "\n".join(
        f"- _{_quote(sent.text)}_  \n  {_flag_desc(sent)}"
        for sent in report.flagged[:8]
    ) or "- None detected."

    citations = "\n".join(
        f"- `{c.kind}`: {_quote(c.text, 100)}"
        for sent in report.sentences for c in sent.citations
    ) or "- None found."

    return f"""# Document Trust Report

**Transparency score: {report.score}/100 — {report.grade}**

> An explainable score: claims that cite checkable sources raise it; vague
> attribution, overclaiming, and loaded language lower it. This is a heuristic
> transparency signal, not a fact-check of whether the claims are *true*.

## Score breakdown

| Component | Points |
| --- | --- |
{breakdown}

## At a glance

| Metric | Value |
| --- | --- |
| Sentences | {s['sentences']} |
| Factual claims | {s['claims']} |
| Claims with a source | {s['sourced_claims']} ({s['citation_coverage']:.0%}) |
| Citations found | {s['citations']} across {s['unique_domains']} domain(s) |
| Vague-attribution sentences | {s['weasel_sentences']} |
| Overclaiming sentences | {s['overclaim_sentences']} |
| Loaded-language sentences | {s['loaded_sentences']} |
| Hedged (calibrated) sentences | {s['hedge_sentences']} |

## Unsupported claims

Statements the analyzer reads as factual claims but found no nearby citation for:

{unsupported}

## Flagged language

{flagged}

## Citations found

{citations}

## How this is computed

Sentences are segmented, then each is checked for (a) whether it is a factual
claim, (b) any citation/source, and (c) red-flag language from small, editable
[lexicons](src/trustlens/lexicons.py). The score is a transparent linear model;
see [`src/trustlens/score.py`](src/trustlens/score.py).
"""
