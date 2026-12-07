"""YELLOW #98 Syntax: Garden-Path syntactic ambiguity detector."""

from __future__ import annotations

import re

from .models import GardenPathFinding, GardenPathReport

_REDUCED_REL_RE = re.compile(
    r"\bthe\s+[a-z]+\s+(?:raced|sent|given|told|found|shown|passed|written|handled)\s+",
    re.IGNORECASE,
)
_BOOL_PRECEDENCE_RE = re.compile(
    r"\b[a-z0-9_]+\s+and\s+[a-z0-9_]+\s+or\s+[a-z0-9_]+\b",
    re.IGNORECASE,
)
_BARE_PRONOUN_START_RE = re.compile(r"^(?:It|This|They)\s+(?:is|are|was|were|must|should)\b")
_SCOPE_AMBIGUITY_RE = re.compile(r"\b(?:all|every)\s+.+?\s+not\b", re.IGNORECASE)


def detect_gardenpath_ambiguity(text: str) -> GardenPathReport:
    """Detect garden-path clauses, boolean precedence traps, and pronoun/scope ambiguity."""
    raw_sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", text) if s.strip()]
    findings: list[GardenPathFinding] = []

    for idx, sent in enumerate(raw_sentences, start=1):
        if _REDUCED_REL_RE.search(sent):
            findings.append(
                GardenPathFinding(
                    sentence_index=idx,
                    pattern_id="GP_REDUCED_RELATIVE",
                    snippet=sent[:120],
                    suggestion=(
                        "Insert explicit relative marker ('that was ...') to prevent garden-path."
                    ),
                )
            )
        if _BOOL_PRECEDENCE_RE.search(sent):
            findings.append(
                GardenPathFinding(
                    sentence_index=idx,
                    pattern_id="GP_BOOLEAN_PRECEDENCE",
                    snippet=sent[:120],
                    suggestion=(
                        "Disambiguate 'A and B or C' using explicit parentheses or bullet list."
                    ),
                )
            )
        if _BARE_PRONOUN_START_RE.match(sent):
            findings.append(
                GardenPathFinding(
                    sentence_index=idx,
                    pattern_id="GP_BARE_PRONOUN_ANTECEDENT",
                    snippet=sent[:120],
                    suggestion="Replace leading 'It/This/They' with the explicit noun phrase.",
                )
            )
        if _SCOPE_AMBIGUITY_RE.search(sent):
            findings.append(
                GardenPathFinding(
                    sentence_index=idx,
                    pattern_id="GP_QUANTIFIER_SCOPE",
                    snippet=sent[:120],
                    suggestion="Clarify quantifier negation ('none of ...' vs 'not all ...').",
                )
            )

    return GardenPathReport(
        clean=len(findings) == 0,
        sentences_checked=len(raw_sentences),
        findings=findings,
    )
