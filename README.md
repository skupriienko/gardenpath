# `sq3r-sapir-gardenpath-syntax`

Zero-dependency Python toolkit combining four structural reading & linguistic precision engines:

1. **Skeleton (`sq3r.py`)**: SQ3R structural pre-reading map & question extractor for specs and papers.
2. **Lexicon (`sapir.py`)**: Sapir-Whorf agency/precision lexical frame analyzer (passive/hedging vs active/precise).
3. **Syntax (`gardenpath.py`)**: Garden-Path syntactic ambiguity detector in requirements & technical prose.
4. **Nosov's Transpiler (`nosov.py`)**: Isomorphic mental-model analogy generator for complex code and math concepts.

## CLI Usage

```bash
sq3r-sapir-gardenpath-syntax sq3r path/to/spec.md --json
sq3r-sapir-gardenpath-syntax sapir path/to/doc.md --json
sq3r-sapir-gardenpath-syntax garden-path path/to/requirements.md --json
sq3r-sapir-gardenpath-syntax analogy recursion --domain cooking --json
sq3r-sapir-gardenpath-syntax selftest --json
sq3r-sapir-gardenpath-syntax version --json
```

## MCP Server (`2026-07-28` stdio JSON-RPC 2.0)

Start via `sq3r-sapir-gardenpath-syntax-mcp` (4 MiB payload guard).

Tools:
- `sq3r_extract_skeleton`: Extract SQ3R structural heading map and survey questions from Markdown.
- `sapir_analyze_lexicon`: Score agency, precision, passive voice, and hedging in prose.
- `gardenpath_detect_ambiguity`: Detect garden-path syntactic traps and attachment ambiguities.
- `nosov_generate_analogy`: Generate isomorphic mental-model analogies across domains.
