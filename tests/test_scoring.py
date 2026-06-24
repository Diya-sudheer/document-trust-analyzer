from trustlens.analyzer import analyze


def test_sourced_claim_scores_higher_than_unsourced():
    sourced = analyze("Aspirin reduced heart attacks by 20% in a 2019 trial (Smith et al. 2019).")
    unsourced = analyze("Aspirin always prevents every heart attack, guaranteed.")
    assert sourced.score > unsourced.score


def test_loaded_and_overclaim_language_lowers_score():
    clean = analyze("The city population reached 2 million in 2020 (Census 2020).")
    hyped = analyze(
        "The city population reached 2 million in 2020 (Census 2020). "
        "This is absolutely shocking and undeniably miraculous."
    )
    assert hyped.score < clean.score


def test_score_within_bounds_and_graded():
    report = analyze("This may help in some cases.")
    assert 0 <= report.score <= 100
    assert report.grade


def test_unsupported_claim_is_flagged():
    report = analyze("The vaccine reduced infections by 50% across all age groups.")
    assert len(report.unsupported_claims) >= 1


def test_breakdown_sums_to_score():
    report = analyze(
        "Everyone knows this miracle cure always works. "
        "A 2020 trial found a 12% effect (Lee et al. 2020)."
    )
    total = max(0.0, min(100.0, sum(value for _, value in report.breakdown)))
    assert round(total) == report.score
