---
name: gardenpath
description: Zero-dependency SQ3R pre-reading skeleton & question extractor, Sapir-Whorf agency/precision analyzer, Garden-Path syntactic ambiguity detector, and Nosov isomorphic analogy transpiler with CLI and MCP 2026-07-28 stdio server.
---

# `gardenpath`

Deterministic structural reading & linguistic precision toolkit (`dependencies=[]`, Python 3.11+).

## CLI Usage

```bash
gardenpath sq3r path/to/spec.md --json
gardenpath sapir path/to/doc.md --json
gardenpath garden-path path/to/requirements.md --json
gardenpath analogy recursion --domain cooking --json
gardenpath selftest --json
gardenpath version --json
```

## MCP Server (`2026-07-28` stdio JSON-RPC 2.0)

Start via `gardenpath-mcp` (4 MiB frame guard):
- `sq3r_extract_skeleton`: Extract SQ3R structural map and survey questions from specs/papers.
- `sapir_analyze_lexicon`: Score agency and precision lexical frames.
- `gardenpath_detect_ambiguity`: Detect garden-path syntactic ambiguity in requirements.
- `nosov_generate_analogy`: Generate isomorphic mental-model analogies for code/math concepts.
