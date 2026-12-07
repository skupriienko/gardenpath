"""YELLOW #27 Lexicon: Sapir-Whorf agency & precision lexical frame analyzer."""

from __future__ import annotations

import re

from .models import SapirLexiconReport

_ACTIVE_VERBS = frozenset(
    {
        "enforce",
        "enforces",
        "verify",
        "verifies",
        "reject",
        "rejects",
        "compute",
        "computes",
        "guarantee",
        "guarantees",
        "require",
        "requires",
        "emit",
        "emits",
        "validate",
        "validates",
        "measure",
        "measures",
        "bound",
        "bounds",
    }
)

_HEDGES = frozenset(
    {
        "maybe",
        "perhaps",
        "somehow",
        "various",
        "several",
        "possibly",
        "might",
        "roughly",
        "approximately",
        "etc",
        "things",
        "stuff",
        "generally",
        "usually",
    }
)

_PASSIVE_RE = re.compile(
    r"\b(?:is|are|was|were|be|been|being)\s+[a-z]+(?:ed|en)\b",
    re.IGNORECASE,
)


def analyze_sapir_lexicon(text: str) -> SapirLexiconReport:
    """Score agency and precision lexical frames in technical prose."""
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())
    word_count = len(words)

    active = sorted({w for w in words if w in _ACTIVE_VERBS})
    hedges = sorted({w for w in words if w in _HEDGES})
    passive = sorted({m.group(0).lower() for m in _PASSIVE_RE.finditer(text)})

    if word_count == 0:
        return SapirLexiconReport(
            word_count=0,
            agency_score=0,
            precision_score=0,
            active_verbs=[],
            hedges=[],
            passive_phrases=[],
        )

    agency = max(0, min(100, 65 + len(active) * 10 - len(passive) * 15))
    precision = max(0, min(100, 90 + len(active) * 3 - len(hedges) * 15 - len(passive) * 5))

    return SapirLexiconReport(
        word_count=word_count,
        agency_score=agency,
        precision_score=precision,
        active_verbs=active,
        hedges=hedges,
        passive_phrases=passive,
    )
