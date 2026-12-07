"""sq3r-sapir-gardenpath-syntax public API."""

from __future__ import annotations

from .gardenpath import detect_gardenpath_ambiguity
from .models import (
    AnalogyReport,
    GardenPathFinding,
    GardenPathReport,
    SapirLexiconReport,
    Sq3rSection,
    Sq3rSkeletonReport,
)
from .nosov import SUPPORTED_DOMAINS, generate_isomorphic_analogy
from .sapir import analyze_sapir_lexicon
from .sq3r import extract_sq3r_skeleton

__version__ = "0.1.0"

__all__ = [
    "__version__",
    "SUPPORTED_DOMAINS",
    "AnalogyReport",
    "GardenPathFinding",
    "GardenPathReport",
    "SapirLexiconReport",
    "Sq3rSection",
    "Sq3rSkeletonReport",
    "analyze_sapir_lexicon",
    "detect_gardenpath_ambiguity",
    "extract_sq3r_skeleton",
    "generate_isomorphic_analogy",
]
