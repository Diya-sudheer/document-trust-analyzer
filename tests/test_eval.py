"""Guardrail: fail CI if detector quality regresses below the measured baseline.

Thresholds sit a margin below the current numbers (claim F1 0.77, red-flag F1
0.91) so ordinary noise does not break the build, but a real regression does.
"""

from evaluation.run_eval import evaluate

METRICS = evaluate()


def test_claim_detection_baseline():
    claim = METRICS["claim_detection"]
    assert claim["precision"] >= 0.85
    assert claim["recall"] >= 0.50
    assert claim["f1"] >= 0.68


def test_red_flag_detection_baseline():
    flag = METRICS["red_flag_detection"]
    assert flag["precision"] >= 0.85
    assert flag["recall"] >= 0.70
    assert flag["f1"] >= 0.80
