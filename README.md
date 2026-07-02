# document-trust-analyzer

[![CI](https://github.com/Diya-sudheer/document-trust-analyzer/actions/workflows/ci.yml/badge.svg)](https://github.com/Diya-sudheer/document-trust-analyzer/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Feed it a document; it returns an **explainable transparency score** — how well
the text supports its factual claims with sources, and how much it leans on
overclaiming, vague attribution, or loaded language. Pure-Python, no model
download, no API key.

**▶ [Try it live in your browser](https://diya-sudheer.github.io/document-trust-analyzer/)** —
the demo runs the *actual* `trustlens` package client-side via Pyodide/WebAssembly.
No server, and nothing you paste leaves your machine.

> ⚠️ This measures **transparency**, not truth. A confident, well-cited lie can
> still score high — the tool flags *how* something is argued, not whether it is
> correct. It's a reading aid, not a fact-checker.

## It discriminates (same analyzer, three documents)

| Document | Score |
| --- | --- |
| *"Studies show this miracle supplement always cures fatigue… the shocking results will stun you."* | **23 / 100 — F (opaque)** |
| A real article mixing cited studies with hype ([sample](examples/sample_article.md)) | **64 / 100 — C (mixed)** |
| *"A 2021 trial found the drug reduced symptoms by 30% (Smith et al. 2021). According to the WHO… [1]. Data: https://…"* | **85 / 100 — A (transparent)** |

## Quick start

```bash
pip install -e .

trust-analyze examples/sample_article.md            # console summary
trust-analyze examples/sample_article.md --format markdown --out report.md
trust-analyze --text "Experts say it always works." --format json
echo "Some text to check." | trust-analyze
```

## How the score works (it shows its work)

Every document is segmented into sentences; each sentence is checked for whether
it's a **factual claim**, whether it carries a **citation**, and any **red-flag
language** from small, editable [lexicons](src/trustlens/lexicons.py). The score
is a transparent linear model — no black box — and every report prints the exact
contribution of each part:

```mermaid
flowchart LR
    D["Document"] --> S["Sentence segmentation"]
    S --> C["Claim detection"]
    S --> X["Citation detection"]
    S --> F["Red-flag lexicons<br/>(overclaim / vague / loaded)"]
    C --> SC["Transparency score<br/>+ breakdown + flagged lines"]
    X --> SC
    F --> SC
```

Example breakdown (from the [sample report](examples/sample_report.md)): base
`+45`, citation coverage `+40`, then penalties for vague attribution,
overclaiming, and loaded language. See [`src/trustlens/score.py`](src/trustlens/score.py).

## Evaluation

The detectors are heuristic, so their quality is **measured**, not asserted —
against [34 hand-labeled sentences](evaluation/cases.py) (including deliberately
hard cases). Reproduce with `python -m evaluation.run_eval`:

| Detector | Precision | Recall | F1 |
| --- | --- | --- | --- |
| Factual-claim detection | **1.00** | 0.62 | **0.77** |
| Red-flag language detection | **1.00** | 0.83 | **0.91** |

High precision, lower recall — for a transparency aid, the safe trade-off (few
false alarms). These thresholds are enforced as a
[pytest guardrail](tests/test_eval.py), and recall is the obvious next
improvement. Full report: [`evaluation/RESULTS.md`](evaluation/RESULTS.md).

## Limitations and roadmap

- **Heuristic, English-only.** Rules + small lexicons, not a learned model. They
  miss claims with no number/entity and hype phrased with out-of-lexicon words
  (that's the recall gap above). **Next:** an embedding or learned classifier,
  measured on the same gold set.
- **Transparency ≠ truth.** It cannot tell whether a cited claim is actually
  supported by its source. A claim-vs-source **grounding/NLI check** is the
  natural next module.
- **Citation detection is structural** (links, DOIs, `(Author, year)`, `[n]`); it
  doesn't yet verify that links resolve or that a reference is relevant.

## Project layout

```text
src/trustlens/
  segment.py     sentence segmentation (joins wrapped lines, keeps structure)
  claims.py      heuristic factual-claim detection
  citations.py   links, DOIs, (Author, year), [n], attribution phrases
  signals.py     red-/green-flag language from lexicons
  lexicons.py    small, editable word/phrase lists
  score.py       explainable linear transparency score + report model
  report.py      Markdown / console rendering
  analyzer.py    orchestration: text -> TrustReport
  cli.py         the `trust-analyze` command
evaluation/      hand-labeled gold set + precision/recall runner
examples/        a sample document and its generated report
tests/           unit tests + the eval guardrail
```

## License

MIT — see [LICENSE](LICENSE).
