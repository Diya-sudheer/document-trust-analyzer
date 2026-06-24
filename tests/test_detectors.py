from trustlens.citations import domain_of, find_citations, has_citation
from trustlens.claims import classify
from trustlens.signals import detect


def test_claim_with_number_is_claim():
    assert classify("The treatment reduced mortality by 40 percent.").is_claim


def test_question_is_not_claim():
    result = classify("What causes the disease in older adults?")
    assert not result.is_claim and "question" in result.signals


def test_short_fragment_is_not_claim():
    assert not classify("It is true.").is_claim


def test_opinion_without_signals_is_not_claim():
    assert not classify("I really like this approach overall.").is_claim


def test_citations_detect_multiple_kinds():
    cites = find_citations("See https://nih.gov/x, (Smith et al. 2020), and [4].")
    kinds = {c.kind for c in cites}
    assert {"url", "parenthetical", "numeric_ref"} <= kinds


def test_doi_detected():
    assert any(c.kind == "doi" for c in find_citations("doi:10.1000/abc123"))


def test_has_citation_false_for_plain_text():
    assert not has_citation("This sentence cites nothing at all.")


def test_domain_of_strips_www():
    assert domain_of("https://www.example.org/path") == "example.org"


def test_signals_detect_each_red_flag():
    flags = detect("Studies show this miracle always works; the results are shocking.")
    assert flags.weasel and flags.overclaim and flags.loaded
    assert flags.has_red_flag


def test_calibrated_hedging_is_not_a_red_flag():
    flags = detect("This may possibly help in some cases.")
    assert flags.hedge and not flags.has_red_flag
