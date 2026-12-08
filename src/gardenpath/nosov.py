"""#294 Nosov's Transpiler: Isomorphic mental-model analogy generator."""

from __future__ import annotations

from .models import AnalogyReport

_ANALOGY_CATALOG: dict[tuple[str, str], tuple[str, str, str, str]] = {
    ("recursion", "cooking"): (
        "Russian-Doll Onion Peeling",
        "Each call peels one outer layer and hands the smaller onion to the same chef.",
        "Problem size strictly shrinks toward the core base case.",
        "No base case (onion never ends -> stack overflow).",
    ),
    ("idempotency", "everyday"): (
        "Elevator Call Button",
        "Pressing the floor button once or ten times summons the same elevator once.",
        "Repeated identical requests leave the final state unchanged after the first.",
        "Non-idempotent counter increment on retry.",
    ),
    ("backpressure", "logistics"): (
        "Warehouse Loading-Dock Signal",
        "When the warehouse bay is full, trucks hold at the gate instead of dumping cargo.",
        "Producer rate adapts to downstream consumer capacity.",
        "Unbounded queue growth causing OOM collapse.",
    ),
    ("consensus", "music"): (
        "Orchestra Tempo Lock",
        "Musicians converge on a single beat even if a few players miss a measure.",
        "Quorum agreement survives f < n/3 faulty participants.",
        "Split-brain tempo divergence above fault threshold.",
    ),
}

SUPPORTED_DOMAINS = frozenset({"everyday", "cooking", "architecture", "music", "logistics"})


def generate_isomorphic_analogy(
    concept: str,
    *,
    domain: str = "everyday",
) -> AnalogyReport:
    """Generate a deterministic isomorphic mental-model analogy for a code/math concept."""
    clean_concept = concept.strip().lower()
    if not clean_concept:
        raise ValueError("concept must be a non-empty string")
    clean_domain = domain.strip().lower()
    if clean_domain not in SUPPORTED_DOMAINS:
        raise ValueError(
            f"Unsupported domain '{domain}'. Expected one of: {sorted(SUPPORTED_DOMAINS)}"
        )

    entry = _ANALOGY_CATALOG.get((clean_concept, clean_domain))
    if entry is not None:
        title, mapping, invariant, boundary = entry
        return AnalogyReport(
            concept=clean_concept,
            domain=clean_domain,
            analogy_title=title,
            structural_mapping=mapping,
            preserved_invariant=invariant,
            failure_boundary=boundary,
        )

    return AnalogyReport(
        concept=clean_concept,
        domain=clean_domain,
        analogy_title=f"{clean_concept.title()} in {clean_domain.title()} Systems",
        structural_mapping=(
            f"Map '{clean_concept}' states and transitions onto bounded {clean_domain} checkpoints."
        ),
        preserved_invariant=(
            f"Input-to-output causality of '{clean_concept}' remains invariant under scale."
        ),
        failure_boundary=(
            f"Analogy breaks when {clean_domain} friction ignores '{clean_concept}' edge limits."
        ),
    )
