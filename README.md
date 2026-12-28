# gardenpath

[![CI](https://github.com/skupriienko/gardenpath/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/gardenpath/actions/workflows/ci.yml) ![Version v0.1.1](https://img.shields.io/badge/version-v0.1.1-blue.svg) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-3776AB.svg) ![Zero Dependencies](https://img.shields.io/badge/dependencies-0%20runtime-2ea44f.svg) ![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-6f42c1.svg) ![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green.svg) [![Try Live](https://img.shields.io/badge/Try%20Live-skupriienko.github.io%2F%23ai--lab-ff69b4.svg)](https://skupriienko.github.io/#ai-lab)

Catch ambiguous specs, passive-voice evasion, and dense unreadable docs before they misroute engineers or LLMs: SQ3R structural mapper, Sapir-Whorf lexical agency scorer, garden-path syntax detector, and analogy transpiler.

## The Problem Ambiguous Specs & Passive-Voice Evasion

Catch ambiguous specs, passive-voice evasion, and dense unreadable docs before they misroute engineers or LLMs: SQ3R structural mapper, Sapir-Whorf lexical agency scorer, garden-path syntax detector, and analogy transpiler.

## Installation

```bash
pip install -e .
```

## Quickstart

Run the verified quickstart script:

```bash
python examples/quickstart.py
gardenpath --help
```

```python
"""Quickstart example for gardenpath."""

from gardenpath import (
    analyze_sapir_lexicon,
    detect_gardenpath_ambiguity,
    extract_sq3r_skeleton,
    generate_isomorphic_analogy,
)

sq = extract_sq3r_skeleton("# Architecture\n## Invariants\nEnforce strict bounds.\n")
assert len(sq.sections) == 2

sapir = analyze_sapir_lexicon("The gate enforces strict bounds and verifies every request.")
assert sapir.precision_score >= 85

gp = detect_gardenpath_ambiguity("The gate enforces strict bounds.")
assert gp.clean is True

analogy = generate_isomorphic_analogy("recursion", domain="cooking")
assert analogy.analogy_title
print("gardenpath quickstart OK:", analogy.analogy_title)
```

## Technical Architecture & Specialist Reference

See [docs/spec.md](docs/spec.md) for the full specification.

| Component | Responsibility |
| :--- | :--- |
| `sq3r.py` | Extracts hierarchical Markdown headings, word budgets, and SQ3R survey questions (`extract_sq3r_skeleton`). |
| `sapir.py` | Scores active agency vs. hedging and passive voice (`analyze_sapir_lexicon`). |
| `gardenpath.py` | Detects garden-path clauses, boolean precedence traps, and scope ambiguity (`detect_gardenpath_ambiguity`). |
| `nosov.py` | Generates deterministic isomorphic mental-model analogies (`generate_isomorphic_analogy`). |
| `cli.py` & `mcp_server.py` | CLI (`sq3r`, `sapir`, `garden-path`, `analogy`, `selftest`, `version`) and MCP server. |

- **CLI subcommands:** `sq3r`, `sapir`, `garden-path`, `analogy`, `selftest`, `version`
- **MCP server:** `gardenpath-mcp` (stdio JSON-RPC 2.0)

## Competitive Comparison Matrix

| Capability | `gardenpath` | `explosion/spaCy` | `stanfordnlp/stanza` | `nikitakit/benepar` | `textstat/textstat` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| SQ3R Markdown skeleton mapping | Yes (`extract_sq3r_skeleton`) | None | None | None | None |
| Sapir-Whorf lexical agency score | Yes (`analyze_sapir_lexicon`) | Manual POS rules | Manual POS rules | None | None |
| Garden-path syntax ambiguity check | Yes (`detect_gardenpath_ambiguity`) | Single-best dep tree | Single-best dep tree | Constituency tree | None |
| Isomorphic analogy transpiler | Yes (`generate_isomorphic_analogy`) | None | None | None | None |
| Runtime dependencies | Zero (`stdlib` + MCP) | Cython + models | PyTorch + models | PyTorch + BERT | Python + pyphen |
| Stdio MCP server | Yes (`gardenpath-mcp`) | None | None | None | None |

See [docs/COMPETITIVE_RESEARCH.md](docs/COMPETITIVE_RESEARCH.md) and [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## When NOT to Use

- You need a full neural dependency parser, LLM grammar rewriter, or multilingual translation engine.
- You are linting source code ASTs rather than English technical specifications, RFCs, or prompts.
- You require statistical readability scores (Flesch-Kincaid) as a standalone metric.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/
