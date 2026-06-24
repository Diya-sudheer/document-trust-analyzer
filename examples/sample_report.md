# Document Trust Report

**Transparency score: 64/100 — C - mixed**

> An explainable score: claims that cite checkable sources raise it; vague
> attribution, overclaiming, and loaded language lower it. This is a heuristic
> transparency signal, not a fact-check of whether the claims are *true*.

## Score breakdown

| Component | Points |
| --- | --- |
| Base | +45.0 |
| Citation coverage | +40.0 |
| Vague attribution | -5.0 |
| Overclaiming | -12.0 |
| Loaded language | -4.0 |

## At a glance

| Metric | Value |
| --- | --- |
| Sentences | 7 |
| Factual claims | 2 |
| Claims with a source | 2 (100%) |
| Citations found | 4 across 1 domain(s) |
| Vague-attribution sentences | 1 |
| Overclaiming sentences | 3 |
| Loaded-language sentences | 1 |
| Hedged (calibrated) sentences | 1 |

## Unsupported claims

Statements the analyzer reads as factual claims but found no nearby citation for:

- None — every detected claim carries a citation.

## Flagged language

- _Everyone knows that screens are destroying our sleep._  
  overclaim: everyone
- _Studies show that blue light from phones always disrupts melatonin, and experts say it is undeniably the single biggest cause of insomnia today._  
  overclaim: always, undeniably; vague: experts say, studies show
- _This miracle three-step routine guarantees perfect sleep in just one week, and the results are absolutely shocking._  
  overclaim: absolutely, miracle; loaded: shocking

## Citations found

- `parenthetical`: (Chang et al. 2018)
- `numeric_ref`: [1]
- `attribution`: According to
- `url`: https://www.sleepfoundation.org/bedroom-environment/blue-light

## How this is computed

Sentences are segmented, then each is checked for (a) whether it is a factual
claim, (b) any citation/source, and (c) red-flag language from small, editable
[lexicons](src/trustlens/lexicons.py). The score is a transparent linear model;
see [`src/trustlens/score.py`](src/trustlens/score.py).

