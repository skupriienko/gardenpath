# gardenpath Technical Specification

**Version:** `0.1.1`  
**License:** `Apache-2.0`  
**Package:** `gardenpath`

## 1. Problem & Scope

Catch ambiguous specs, passive-voice evasion, and dense unreadable docs before they misroute engineers or LLMs: SQ3R structural mapper, Sapir-Whorf lexical agency scorer, garden-path syntax detector, and analogy transpiler.

## 2. Module Architecture

- **`sq3r.py`**: Extracts hierarchical Markdown headings, word budgets, and SQ3R survey questions (`extract_sq3r_skeleton`).
- **`sapir.py`**: Scores active agency vs. hedging and passive voice (`analyze_sapir_lexicon`).
- **`gardenpath.py`**: Detects garden-path clauses, boolean precedence traps, and scope ambiguity (`detect_gardenpath_ambiguity`).
- **`nosov.py`**: Generates deterministic isomorphic mental-model analogies (`generate_isomorphic_analogy`).
- **`cli.py` & `mcp_server.py`**: CLI (`sq3r`, `sapir`, `garden-path`, `analogy`, `selftest`, `version`) and MCP server.

## 3. CLI & MCP Interface

- **CLI binary:** `gardenpath` (subcommands: `sq3r`, `sapir`, `garden-path`, `analogy`, `selftest`, `version`)
- **MCP server:** `gardenpath-mcp` (stdio JSON-RPC 2.0, protocol `2026-07-28`)

## 4. Invariants

- Zero third-party runtime dependencies (`dependencies = []`).
- Deterministic outputs for identical inputs.
- Strict type checking (`mypy --strict`) and zero-warning test suite (`pytest -q`).
