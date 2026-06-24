"""Lightweight, dependency-free sentence segmentation.

Good enough for trust analysis without pulling in spaCy/NLTK: it splits on
sentence-ending punctuation while protecting common abbreviations, and treats
list items and headings as their own units. The approach is deliberately simple
and documented, in keeping with the project's "explainable, no black box" goal.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

# Abbreviations whose trailing period should NOT end a sentence.
_ABBREVIATIONS = {
    "dr", "mr", "mrs", "ms", "prof", "sr", "jr", "st", "vs", "etc", "e.g",
    "i.e", "fig", "no", "vol", "al", "u.s", "u.k", "ph.d", "approx",
}

_SENTENCE_END = re.compile(r"([.!?]+)(\s+|$)")


@dataclass(frozen=True)
class Sentence:
    text: str
    index: int
    is_heading: bool = False
    is_list_item: bool = False


def _looks_like_abbreviation(chunk: str) -> bool:
    tail = chunk.rstrip(".").split()[-1].lower() if chunk.strip(". ") else ""
    return tail in _ABBREVIATIONS


def _split_block(block: str) -> list[str]:
    sentences: list[str] = []
    start = 0
    for match in _SENTENCE_END.finditer(block):
        candidate = block[start : match.end()].strip()
        if not candidate:
            continue
        if _looks_like_abbreviation(block[start : match.start(1) + 1]):
            continue
        sentences.append(candidate)
        start = match.end()
    remainder = block[start:].strip()
    if remainder:
        sentences.append(remainder)
    return sentences


def segment(text: str) -> list[Sentence]:
    """Split ``text`` into sentences, preserving heading/list structure.

    Soft-wrapped lines inside a paragraph are joined before splitting, so a
    sentence broken across physical lines is not mistaken for several sentences.
    Blank lines, headings, and list items end a paragraph.
    """
    sentences: list[Sentence] = []
    index = 0
    paragraph: list[str] = []

    def flush() -> None:
        nonlocal index
        if not paragraph:
            return
        block = " ".join(paragraph)
        paragraph.clear()
        for piece in _split_block(block):
            sentences.append(Sentence(piece, index))
            index += 1

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            flush()
            continue
        if re.match(r"^#{1,6}\s", line):
            flush()
            sentences.append(Sentence(line.lstrip("# ").strip(), index, is_heading=True))
            index += 1
            continue
        if re.match(r"^([-*+]|\d+[.)])\s+", line):
            flush()
            body = re.sub(r"^([-*+]|\d+[.)])\s+", "", line)
            for piece in _split_block(body):
                sentences.append(Sentence(piece, index, is_list_item=True))
                index += 1
            continue
        paragraph.append(line)
    flush()
    return sentences
