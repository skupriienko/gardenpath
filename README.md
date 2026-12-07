# sq3r-sapir-gardenpath-syntax

[![CI](https://github.com/skupriienko/sq3r-sapir-gardenpath-syntax/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/sq3r-sapir-gardenpath-syntax/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg) ![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green.svg)

Zero-dependency SQ3R structural pre-reader, Sapir-Whorf lexical agency analyzer, garden-path ambiguity detector, and analogy generator.

## Why It Exists & Architecture

Dense technical specifications and prompts often hide syntactic ambiguity, passive-voice evasion, and buried structure. `sq3r-sapir-gardenpath-syntax` extracts structural reading maps (SQ3R), measures lexical agency and precision, flags garden-path sentences before they misroute readers or LLMs, and generates clarifying analogies.

### Module Layout

- `sq3r.py` — Structural pre-reading map and question extractor.
- `sapir.py` — Lexical agency and precision frame analyzer.
- `gardenpath.py` — Syntactic garden-path ambiguity detector.
- `nosov.py` — Structural analogy generator for complex technical concepts.
- `cli.py` & `mcp_server.py` — CLI (`sq3r`, `sapir`, `garden-path`, `analogy`) and MCP server.

## Installation

```bash
pip install "git+https://github.com/skupriienko/sq3r-sapir-gardenpath-syntax.git"
```

## Quickstart

### CLI

```bash
sq3r-sapir-gardenpath-syntax sq3r --text "# Architecture\nOverview of the pipeline."
sq3r-sapir-gardenpath-syntax garden-path --text "The complex houses married and single soldiers."
sq3r-sapir-gardenpath-syntax selftest
```

Available CLI subcommands: `sq3r`, `sapir`, `garden-path`, `analogy`, `selftest`, `version`.

### Python API

```python
from sq3r_sapir_gardenpath_syntax.gardenpath import detect_garden_path

findings = detect_garden_path("The old man the boat.")
print(findings)
```

### MCP Server (Stdio JSON-RPC 2.0)

```json
{
  "mcpServers": {
    "sq3r-sapir-gardenpath-syntax": {
      "command": "sq3r-sapir-gardenpath-syntax-mcp",
      "args": []
    }
  }
}
```

Exposed MCP tools: `sq3r_extract_skeleton`, `sapir_analyze_lexicon`, `gardenpath_detect_ambiguity`, `nosov_generate_analogy`.

All MCP tools communicate over newline-delimited JSON-RPC 2.0 on `stdio` with deterministic outputs and zero external network calls.

## Development & Verification

```bash
pytest -q
```

See [SECURITY.md](SECURITY.md) for vulnerability reporting.

## License

Licensed under **Apache-2.0**. See [LICENSE](LICENSE) for details.
