"""Mutation-sensitivity tests for sq3r-sapir-gardenpath-syntax."""

from __future__ import annotations

import pytest

from sq3r_sapir_gardenpath_syntax import (
    analyze_sapir_lexicon,
    detect_gardenpath_ambiguity,
    generate_isomorphic_analogy,
)


def test_mutation_empty_concept_raises() -> None:
    with pytest.raises(ValueError, match="concept"):
        generate_isomorphic_analogy("   ")


def test_mutation_unknown_domain_raises() -> None:
    with pytest.raises(ValueError, match="Unsupported domain"):
        generate_isomorphic_analogy("recursion", domain="astrology")


def test_mutation_quantifier_scope_detected() -> None:
    rep = detect_gardenpath_ambiguity("All requests are not allowed during maintenance.")
    assert rep.clean is False
    assert rep.findings[0].pattern_id == "GP_QUANTIFIER_SCOPE"


def test_mutation_empty_text_sapir_returns_zero() -> None:
    rep = analyze_sapir_lexicon("   ")
    assert rep.word_count == 0
    assert rep.agency_score == 0
    assert rep.precision_score == 0
