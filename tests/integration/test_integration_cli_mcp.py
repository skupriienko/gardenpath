"""Integration tests for CLI and MCP 2026-07-28 stdio server."""

from __future__ import annotations

import io
import json
from pathlib import Path

from sq3r_sapir_gardenpath_syntax.cli import main as cli_main
from sq3r_sapir_gardenpath_syntax.mcp_server import (
    MCP_PROTOCOL_VERSION,
    TOOLS,
    serve_stdio,
)


def test_integration_cli_commands(tmp_path: Path) -> None:
    assert cli_main(["version", "--json"]) == 0
    assert cli_main(["selftest", "--json"]) == 0
    assert cli_main(["analogy", "recursion", "--domain", "cooking", "--json"]) == 0

    spec = tmp_path / "spec.md"
    spec.write_text("# Overview\nThe service enforces strict timeouts.\n", encoding="utf-8")
    assert cli_main(["sq3r", str(spec), "--json"]) == 0
    assert cli_main(["sapir", str(spec), "--json"]) == 0
    assert cli_main(["garden-path", str(spec), "--json"]) == 0


def test_integration_mcp_stdio_roundtrip() -> None:
    assert len(TOOLS) >= 4
    reqs = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
        {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {
                "name": "sq3r_extract_skeleton",
                "arguments": {"markdown_text": "# Title\nBody text.\n"},
            },
        },
        {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {
                "name": "nosov_generate_analogy",
                "arguments": {"concept": "idempotency", "domain": "everyday"},
            },
        },
    ]
    in_buf = io.StringIO("\n".join(json.dumps(r) for r in reqs) + "\n")
    out_buf = io.StringIO()
    assert serve_stdio(stdin=in_buf, stdout=out_buf) == 0

    lines = [json.loads(line) for line in out_buf.getvalue().splitlines() if line.strip()]
    assert len(lines) == 4
    assert lines[0]["result"]["protocolVersion"] == MCP_PROTOCOL_VERSION
    assert len(lines[1]["result"]["tools"]) == 4
    sq_out = json.loads(lines[2]["result"]["content"][0]["text"])
    assert sq_out["max_depth"] == 1
    an_out = json.loads(lines[3]["result"]["content"][0]["text"])
    assert an_out["analogy_title"] == "Elevator Call Button"
