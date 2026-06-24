"""Word and phrase lists that drive the trust signals.

These are intentionally small, human-readable, and editable -- a trust tool
should be transparent about its own heuristics rather than hiding them in a
model. Each list is documented with what it is meant to catch and why it affects
trust.
"""

# Sweeping, absolute statements that rarely survive scrutiny ("always", "proven").
# High counts suggest overclaiming.
OVERCLAIM = {
    "always", "never", "everyone", "nobody", "everything", "nothing",
    "guaranteed", "guarantee", "proven", "undeniable", "undeniably",
    "definitely", "certainly", "absolutely", "completely", "totally",
    "entirely", "impossible", "irrefutable", "unquestionable", "miracle",
    "miraculous", "cure", "100%", "foolproof", "flawless",
}

# Vague attributions that gesture at evidence without naming a source.
WEASEL = {
    "studies show", "study shows", "studies suggest", "research shows",
    "research suggests", "experts say", "experts agree", "scientists say",
    "scientists believe", "it is said", "it is believed", "it is known",
    "it is well known", "many believe", "many say", "some say", "some believe",
    "people say", "sources say", "critics say", "reportedly", "allegedly",
    "widely believed", "widely known", "rumor has it",
}

# Emotionally loaded / sensational language that pressures the reader.
LOADED = {
    "shocking", "shockingly", "stunning", "devastating", "horrific",
    "outrageous", "terrifying", "unbelievable", "incredible", "explosive",
    "bombshell", "jaw-dropping", "mind-blowing", "catastrophic", "sensational",
    "scandalous", "alarming",
}

# Calibrated hedging. In moderation this is a sign of honesty, not weakness,
# so it is reported but does not penalise the score.
HEDGES = {
    "may", "might", "could", "possibly", "perhaps", "appears", "seems",
    "suggests", "likely", "unlikely", "approximately", "estimated",
    "potential", "potentially", "tends to", "in some cases", "generally",
}

# Verbs that signal a checkable, declarative assertion (used for claim detection).
ASSERTION_VERBS = {
    "is", "are", "was", "were", "be", "been", "being", "has", "have", "had",
    "causes", "cause", "caused", "increases", "increase", "increased",
    "reduces", "reduce", "reduced", "decreases", "decreased", "improves",
    "improved", "prevents", "prevent", "prevented", "leads", "led", "results",
    "resulted", "shows", "showed", "found", "demonstrates", "demonstrated",
    "proves", "proved", "contains", "affects", "affected", "kills", "raises",
    "lowers", "lowered", "costs", "cost", "ranks", "remains", "becomes",
}
