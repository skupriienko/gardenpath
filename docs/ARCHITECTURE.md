# `gardenpath` Architecture

## Overview

`gardenpath` is a zero-dependency, offline specification-clarity linter (`dependencies = []`, Python 3.11+ stdlib only). It prevents ambiguous technical specs, passive-voice evasion, and dense unreadable documents from misrouting engineers or LLMs by combining four deterministic modules: an **SQ3R structural mapper** (`sq3r.py`), a **Sapir-Whorf lexical agency scorer** (`sapir.py`), a **garden-path syntax ambiguity detector** (`gardenpath.py`), and a **deterministic isomorphic analogy transpiler** (`nosov.py`).

The package exposes a 6-subcommand CLI (`sq3r`, `sapir`, `garden-path`, `analogy`, `selftest`, `version`) and a stdio JSON-RPC 2.0 MCP server (`gardenpath-mcp`, `MCP 2026-07-28`) with zero external network calls or neural parser downloads.

## Dual-Plane System Architecture

```text
  Markdown Specification / Prose Clause / Concept + Target Domain
                                 |
                                 v
  +-----------------------------------------------------------------+
  |  Public Surface: CLI (gardenpath) | Python SDK | gardenpath-mcp |
  |  sq3r | sapir | garden-path | analogy | selftest | version      |
  +------------------------------+----------------------------------+
                                 |
                                 v
  +-----------------------------------------------------------------+
  |          Zero-Dependency Modules (src/gardenpath/)              |
  |  sq3r.py       -> extract_sq3r_skeleton()                       |
  |  sapir.py      -> analyze_sapir_lexicon() (precision_score)     |
  |  gardenpath.py -> detect_gardenpath_ambiguity() (clean flag)    |
  |  nosov.py      -> generate_isomorphic_analogy()                 |
  +------------------------------+----------------------------------+
                                 |
                                 v
       Deterministic JSON Diagnostics & Exit Code (0 / non-zero)
```

## Module & Symbol Responsibilities

| Path / Component | Key Symbols / Commands | Responsibility |
| :--- | :--- | :--- |
| `src/gardenpath/sq3r.py` | `extract_sq3r_skeleton()` | Extracts hierarchical Markdown headings, word budgets, and SQ3R survey questions from technical specifications. |
| `src/gardenpath/sapir.py` | `analyze_sapir_lexicon()` | Scores active lexical agency versus hedging and passive-voice evasion (`precision_score`). |
| `src/gardenpath/gardenpath.py` | `detect_gardenpath_ambiguity()` | Flags garden-path clauses, boolean precedence traps, and scope ambiguity (`clean` boolean + findings). |
| `src/gardenpath/nosov.py` | `generate_isomorphic_analogy()` | Generates deterministic isomorphic mental-model analogies (e.g., `"recursion"` mapped to `domain="cooking"`). |
| `src/gardenpath/cli.py` | `sq3r`, `sapir`, `garden-path`, `analogy`, `selftest`, `version` | Deterministic CLI interface with `--json` output. |
| `src/gardenpath/mcp_server.py` | `gardenpath-mcp` | Stdio JSON-RPC 2.0 MCP server exposing bounded local spec-clarity tools offline. |

## Four Core Primitives

1. **SQ3R Structural Mapper (`sq3r.py`):** Converts flat Markdown into a structured heading hierarchy with word-budget checks and survey questions for rapid engineering review.
2. **Sapir-Whorf Lexical Agency Scorer (`sapir.py`):** Rewards explicit subject-verb-object agency and penalizes hedging or passive evasion.
3. **Garden-Path Ambiguity Detector (`gardenpath.py`):** Detects clause patterns that force human readers or LLMs to backtrack/reparse (reduced relatives, boolean `and`/`or` precedence traps, scope ambiguity).
4. **Isomorphic Analogy Transpiler (`nosov.py`):** Maps technical abstractions into concrete cross-domain analogies deterministically without LLM hallucinations.

## AIAG-VDA FMEA Table

| Failure Mode | Potential Effect | Severity | Cause | Occurrence | Detection | Mitigation |
| :--- | :--- | :---: | :--- | :---: | :--- | :--- |
| Boolean precedence ambiguity in spec | Engineers implement opposite rule | 8 | Unparenthesized `A and B or C` | 4 | `detect_gardenpath_ambiguity()` | Flag clause and require explicit grouping |
| Passive-voice evasion hides owner | Unowned reliability/security tasks | 7 | *"Tokens are validated"* with no actor | 4 | `analyze_sapir_lexicon()` | Flag low `precision_score` and name the actor |
| Deeply buried Markdown spec | Readers miss critical invariants | 6 | Flat wall of text with no headings | 3 | `extract_sq3r_skeleton()` | Enforce heading hierarchy and word budgets |
| Confused for neural constituency parser | Missed deep treebank parse | 5 | Expecting Benepar/Stanza output | 3 | Docs review | Explicitly document non-goals in `When NOT to Use` |
| Hallucinated analogies in onboarding | Misleading mental models | 6 | Free-form LLM analogy generation | 3 | `generate_isomorphic_analogy()` | Use deterministic curated analogy mappings |

## Operational Boundaries & Non-Goals

- **Not a Full Neural Dependency/Constituency Parser:** Use **`explosion/spaCy`**, **`stanfordnlp/stanza`**, or **`nikitakit/benepar`** when you need full Universal Dependencies or Penn Treebank constituency trees.
- **Not a Source-Code AST Linter:** Targets English technical specs, RFCs, and prompts rather than Python/Rust/JS syntax trees.
- **Not a Standalone Readability Formula Calculator:** Use **`textstat/textstat`** when you specifically need Flesch-Kincaid, Gunning Fog, or SMOG grade-level indices.

## Verification Strategy

- `pytest -q` executes unit and integration tests under `tests/`.
- `ruff check .` (`line-length = 100`, rules `E,F,I,UP,B,SIM`) and `mypy --strict` enforce style and typing (`py.typed`).
- `examples/quickstart.py` validates all four modules end to end.
- `gardenpath selftest` confirms instant offline runtime health.

## Compatibility & Runtime Matrix

| Environment | Support | Notes |
| :--- | :--- | :--- |
| Python 3.11–3.12+ | Primary | Zero third-party runtime dependencies (`dependencies = []`) |
| CLI (`gardenpath`) | Supported | 6 deterministic subcommands |
| MCP (`gardenpath-mcp`) | Supported | Stdio JSON-RPC 2.0 server (`MCP 2026-07-28`) |
| Air-Gapped Spec CI | Supported | Zero model downloads or network calls |

## Additional Implementation Notes

- **Zero External Telemetry:** Draft RFCs, architecture specs, and prompts never leave the local host.
- **Apache-2.0 License:** Permissive open-source licensing (`LICENSE`) suitable for enterprise docs-as-code stacks.
- **Typed API:** Ships `py.typed` and passes `mypy --strict` across Python 3.11–3.12+.
- **Fast Cold Start:** Pure Python stdlib runs in milliseconds with no PyTorch or spaCy model warm-up.
- **Deterministic Outputs:** Repeated executions on identical Markdown return identical scores and findings.
- **Modular Structure:** Keeps `sq3r.py`, `sapir.py`, `gardenpath.py`, and `nosov.py` cleanly separated.
- **Interactive Lab:** Paired with browser demo at `https://skupriienko.github.io/gardenpath/`.
- **Minimal Attack Surface:** Pure Python standard library eliminates transitive dependency CVEs.
- **Cross-Platform:** Executes identically on Linux, macOS, and Windows workstations.
- **No Cloud Lock-In:** Requires no API keys, accounts, or external SaaS services.
- **Clear Non-Goals:** Excludes neural dependency parsing, multilingual translation, and code AST linting.
- **CI/CD Ready:** Deterministic JSON diagnostics plug cleanly into docs-as-code pull-request gates.
- **Psycholinguistic Grounding:** Targets structural garden-path patterns highlighted in human/LLM parsing research.
- **Complementary Tooling:** Pairs cleanly with `textstat` (grade levels) and `spaCy`/`Benepar` (deep parse trees).
- **No Side Effects:** Reads caller-supplied Markdown/prose strictly read-only.
- **Subprocess Free:** Pure Python stdlib runs in-process with zero external binaries.
- **Clean Exit Codes:** Deterministic pass/fail statuses support docs-as-code CI gates.
- **Lightweight Container Fit:** Fits inside minimal Python 3.11+ CI images without ML models.
- **Strict Type Safety:** Passes `mypy --strict` with `py.typed`.
- **Code Hygiene:** Enforces `ruff` (`line-length = 100`, rules `E,F,I,UP,B,SIM`).
- **Privacy First:** Zero outbound HTTP calls, API keys, or external telemetry.
- **Reproducible Results:** Identical inputs always yield identical `precision_score`, `clean`, and analogy outputs.
- **Simple Onboarding:** `pip install -e .` requires zero third-party packages.
- **Clear Documentation:** Links directly to `docs/spec.md`, `docs/ARCHITECTURE.md`, and `docs/COMPETITIVE_RESEARCH.md`.
- **Bounded Scope:** Excludes neural dependency parsing, multilingual translation, and code AST linting.
- **CI/CD Ready:** Emits structured JSON diagnostics for pull-request review automation.
