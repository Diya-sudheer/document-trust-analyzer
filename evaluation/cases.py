"""Hand-labeled gold sentences for evaluating the heuristic detectors.

Each sentence is labeled by human judgement (not by the detector) for two tasks:

* ``is_claim``    -- is it a checkable factual assertion?
* ``red_flag``    -- does it use overclaiming, vague-attribution, or loaded language?

The set deliberately includes hard cases the lexicon/heuristics will miss (hype
phrased with words outside the lexicon, claims with no number or named entity).
That keeps the reported precision/recall honest rather than circular.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Labeled:
    text: str
    is_claim: bool
    red_flag: bool


CASES: list[Labeled] = [
    # --- factual claims, no red flags ---
    Labeled("The vaccine reduced hospitalizations by 70% in the 2021 study.", True, False),
    Labeled("Global temperatures rose by 1.1 degrees since 1900.", True, False),
    Labeled("The company's revenue increased 12% last quarter.", True, False),
    Labeled("Electric cars produce fewer emissions than gasoline cars.", True, False),
    Labeled("The drug was approved by regulators in 2018.", True, False),
    Labeled("Most patients recovered within two weeks.", True, False),
    Labeled("Researchers at Stanford found a link between sleep and immunity.", True, False),
    Labeled("The study enrolled 1,200 participants over three years.", True, False),
    Labeled("The bridge is the longest in Europe.", True, False),
    Labeled("Smoking causes disease in the majority of long-term users.", True, False),
    # --- factual claims that ALSO carry red-flag language ---
    Labeled("Aspirin always prevents every heart attack.", True, True),
    Labeled("This miracle supplement cures diabetes in just one week.", True, True),
    Labeled("Vitamin C undeniably prevents the common cold, scientists say.", True, True),
    # --- claims the heuristics may miss (no number/entity) -- honest recall hits ---
    Labeled("Studies show that coffee improves memory.", True, True),
    Labeled("The medication may cause mild drowsiness.", True, False),
    Labeled("The new policy raised wages.", True, False),
    # --- non-claims, no red flags ---
    Labeled("What are the side effects of this medication?", False, False),
    Labeled("How does the vaccine actually work?", False, False),
    Labeled("I think this is a thoughtful approach.", False, False),
    Labeled("Please consult your doctor before starting.", False, False),
    Labeled("In this section, we discuss the methods.", False, False),
    Labeled("Thanks for reading this guide.", False, False),
    Labeled("It depends on your situation.", False, False),
    Labeled("See the chart below for details.", False, False),
    Labeled("We will cover three topics in this report.", False, False),
    Labeled("The weather today is mild and pleasant.", False, False),
    # --- non-claims that DO carry red-flag language ---
    Labeled("This is shocking and absolutely outrageous.", False, True),
    Labeled("Everyone knows that, of course.", False, True),
    Labeled("Experts say it is the way forward.", False, True),
    Labeled("It is widely believed that the diet works.", False, True),
    Labeled("Allegedly, the official accepted bribes.", False, True),
    Labeled("The results were absolutely incredible and stunning.", False, True),
    # --- red-flag phrasing OUTSIDE the lexicon -- honest recall misses ---
    Labeled("This groundbreaking, revolutionary method changes the game.", False, True),
    Labeled("Doctors hate this one weird trick.", False, True),
]
