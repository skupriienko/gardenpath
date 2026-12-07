"""Unit tests for sq3r-sapir-gardenpath-syntax."""

from __future__ import annotations

from sq3r_sapir_gardenpath_syntax import (
    analyze_sapir_lexicon,
    detect_gardenpath_ambiguity,
    extract_sq3r_skeleton,
    generate_isomorphic_analogy,
)


def test_sq3r_skeleton_ignores_code_fence_headings() -> None:
    md = (
        "# System Spec\nIntro words here.\n"
        "```bash\n# Not a heading\n```\n"
        "## Guarantees\nEnforce invariants.\n"
    )
    rep = extract_sq3r_skeleton(md)
    assert len(rep.sections) == 2
    assert rep.max_depth == 2
    assert rep.sections[0].title == "System Spec"
    assert "System Spec" in rep.sections[0].survey_question


def test_sapir_lexicon_active_vs_hedged_passive() -> None:
    strong = analyze_sapir_lexicon("The validator enforces bounds and rejects malformed payloads.")
    weak = analyze_sapir_lexicon("Maybe various things were processed somehow by the system.")
    assert strong.agency_score > weak.agency_score
    assert strong.precision_score > weak.precision_score
    assert "maybe" in weak.hedges
    assert "were processed" in weak.passive_phrases


def test_gardenpath_detects_classic_traps() -> None:
    text = (
        "The horse raced past the barn fell. "
        "Enable flagA and flagB or flagC in production. "
        "It is required before startup."
    )
    rep = detect_gardenpath_ambiguity(text)
    assert rep.clean is False
    patterns = {f.pattern_id for f in rep.findings}
    assert "GP_REDUCED_RELATIVE" in patterns
    assert "GP_BOOLEAN_PRECEDENCE" in patterns
    assert "GP_BARE_PRONOUN_ANTECEDENT" in patterns


def test_nosov_analogy_catalog_and_fallback() -> None:
    cat = generate_isomorphic_analogy("recursion", domain="cooking")
    assert cat.analogy_title == "Russian-Doll Onion Peeling"
    custom = generate_isomorphic_analogy("merkle_tree", domain="architecture")
    assert custom.concept == "merkle_tree"
    assert custom.domain == "architecture"
