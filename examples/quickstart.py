"""Quickstart example for gardenpath."""

from gardenpath import (
    analyze_sapir_lexicon,
    detect_gardenpath_ambiguity,
    extract_sq3r_skeleton,
    generate_isomorphic_analogy,
)

sq = extract_sq3r_skeleton("# Architecture\n## Invariants\nEnforce strict bounds.\n")
assert len(sq.sections) == 2  # noqa: S101

sapir = analyze_sapir_lexicon("The gate enforces strict bounds and verifies every request.")
assert sapir.precision_score >= 85  # noqa: S101

gp = detect_gardenpath_ambiguity("The gate enforces strict bounds.")
assert gp.clean is True  # noqa: S101

analogy = generate_isomorphic_analogy("recursion", domain="cooking")
assert analogy.analogy_title  # noqa: S101
print("gardenpath quickstart OK:", analogy.analogy_title)
