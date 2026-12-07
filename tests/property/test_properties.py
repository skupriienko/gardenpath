"""Property-based invariant tests for sq3r-sapir-gardenpath-syntax."""

from __future__ import annotations

import random

from sq3r_sapir_gardenpath_syntax import (
    SUPPORTED_DOMAINS,
    analyze_sapir_lexicon,
    extract_sq3r_skeleton,
    generate_isomorphic_analogy,
)


def test_property_sq3r_depth_and_word_bounds() -> None:
    rng = random.Random(33)
    for _ in range(15):
        levels = [rng.randint(1, 5) for _ in range(rng.randint(1, 8))]
        md = "\n".join(f"{'#' * lvl} Section {i}\nword one two.\n" for i, lvl in enumerate(levels))
        rep = extract_sq3r_skeleton(md)
        assert len(rep.sections) == len(levels)
        assert rep.max_depth == max(levels)
        assert rep.estimated_read_minutes >= 0.0


def test_property_sapir_scores_bounded_0_100() -> None:
    samples = [
        "",
        "enforce verify reject compute guarantee",
        "maybe perhaps somehow various several possibly might roughly were processed is handled",
    ]
    for s in samples:
        rep = analyze_sapir_lexicon(s)
        assert 0 <= rep.agency_score <= 100
        assert 0 <= rep.precision_score <= 100


def test_property_nosov_determinism_all_domains() -> None:
    for dom in sorted(SUPPORTED_DOMAINS):
        a = generate_isomorphic_analogy("backpressure", domain=dom)
        b = generate_isomorphic_analogy("backpressure", domain=dom)
        assert a == b
