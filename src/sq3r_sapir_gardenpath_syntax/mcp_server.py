"""MCP 2026-07-28 stdio JSON-RPC 2.0 server for sq3r-sapir-gardenpath-syntax."""

from __future__ import annotations

import json
import sys
from typing import Any, TextIO

from . import __version__
from .gardenpath import detect_gardenpath_ambiguity
from .nosov import SUPPORTED_DOMAINS, generate_isomorphic_analogy
from .sapir import analyze_sapir_lexicon
from .sq3r import extract_sq3r_skeleton

MCP_PROTOCOL_VERSION = "2026-07-28"
SERVER_NAME = "sq3r-sapir-gardenpath-syntax-mcp"
SERVER_VERSION = __version__
MAX_PAYLOAD_BYTES = 4 * 1024 * 1024  # 4 MiB payload guard

TOOLS: list[dict[str, Any]] = [
    {
        "name": "sq3r_extract_skeleton",
        "description": "Extract SQ3R structural heading map and survey questions from Markdown.",
        "inputSchema": {
            "type": "object",
            "properties": {"markdown_text": {"type": "string"}},
            "required": ["markdown_text"],
        },
    },
    {
        "name": "sapir_analyze_lexicon",
        "description": "Score agency, precision, passive voice, and hedging in technical prose.",
        "inputSchema": {
            "type": "object",
            "properties": {"text": {"type": "string"}},
            "required": ["text"],
        },
    },
    {
        "name": "gardenpath_detect_ambiguity",
        "description": "Detect garden-path syntactic traps and attachment ambiguities.",
        "inputSchema": {
            "type": "object",
            "properties": {"text": {"type": "string"}},
            "required": ["text"],
        },
    },
    {
        "name": "nosov_generate_analogy",
        "description": "Generate isomorphic mental-model analogies across domains.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "concept": {"type": "string"},
                "domain": {"type": "string", "enum": sorted(SUPPORTED_DOMAINS)},
            },
            "required": ["concept"],
        },
    },
]


def _jsonrpc_result(req_id: Any, result: Any) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "result": result}


def _jsonrpc_error(req_id: Any, code: int, message: str) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": message}}


def _tool_text_response(data: dict[str, Any], is_error: bool = False) -> dict[str, Any]:
    return {
        "content": [{"type": "text", "text": json.dumps(data, sort_keys=True)}],
        "isError": is_error,
    }


def _dispatch_tool(name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    if name == "sq3r_extract_skeleton":
        md = arguments.get("markdown_text")
        if not isinstance(md, str):
            return _tool_text_response({"error": "'markdown_text' string required"}, is_error=True)
        return _tool_text_response(extract_sq3r_skeleton(md).to_dict())

    if name == "sapir_analyze_lexicon":
        text = arguments.get("text")
        if not isinstance(text, str):
            return _tool_text_response({"error": "'text' string required"}, is_error=True)
        return _tool_text_response(analyze_sapir_lexicon(text).to_dict())

    if name == "gardenpath_detect_ambiguity":
        text = arguments.get("text")
        if not isinstance(text, str):
            return _tool_text_response({"error": "'text' string required"}, is_error=True)
        rep = detect_gardenpath_ambiguity(text)
        return _tool_text_response(rep.to_dict(), is_error=not rep.clean)

    if name == "nosov_generate_analogy":
        concept = arguments.get("concept")
        domain = arguments.get("domain", "everyday")
        if not isinstance(concept, str) or not isinstance(domain, str):
            return _tool_text_response(
                {"error": "'concept' and 'domain' must be strings"},
                is_error=True,
            )
        try:
            an = generate_isomorphic_analogy(concept, domain=domain)
            return _tool_text_response(an.to_dict())
        except ValueError as exc:
            return _tool_text_response({"error": str(exc)}, is_error=True)

    raise KeyError(name)


def handle_raw_line(raw_line: str) -> dict[str, Any] | None:
    """Process a single JSON-RPC 2.0 request line with a 4 MiB payload guard."""
    encoded_len = len(raw_line.encode("utf-8"))
    if encoded_len > MAX_PAYLOAD_BYTES:
        return _jsonrpc_error(
            None,
            -32600,
            f"Payload exceeds 4 MiB limit ({encoded_len} bytes > {MAX_PAYLOAD_BYTES})",
        )
    try:
        req = json.loads(raw_line)
    except json.JSONDecodeError as exc:
        return _jsonrpc_error(None, -32700, f"Parse error: {exc}")

    if not isinstance(req, dict) or req.get("jsonrpc") != "2.0":
        return _jsonrpc_error(None, -32600, "Invalid JSON-RPC 2.0 request")

    req_id = req.get("id")
    method = req.get("method")
    params = req.get("params") or {}
    if not isinstance(method, str):
        return _jsonrpc_error(req_id, -32600, "Missing method name")

    if req_id is None and method.startswith("notifications/"):
        return None

    if method == "initialize":
        return _jsonrpc_result(
            req_id,
            {
                "protocolVersion": MCP_PROTOCOL_VERSION,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
            },
        )

    if method == "ping":
        return _jsonrpc_result(req_id, {})

    if method == "tools/list":
        return _jsonrpc_result(req_id, {"tools": TOOLS})

    if method == "tools/call":
        if not isinstance(params, dict):
            return _jsonrpc_error(req_id, -32602, "params must be an object")
        tool_name = params.get("name")
        arguments = params.get("arguments") or {}
        if not isinstance(tool_name, str) or not isinstance(arguments, dict):
            return _jsonrpc_error(req_id, -32602, "Invalid tool name or arguments")
        try:
            res = _dispatch_tool(tool_name, arguments)
            return _jsonrpc_result(req_id, res)
        except KeyError:
            return _jsonrpc_error(req_id, -32602, f"Unknown tool: {tool_name}")

    return _jsonrpc_error(req_id, -32601, f"Method not found: {method}")


def serve_stdio(stdin: TextIO | None = None, stdout: TextIO | None = None) -> int:
    """Run blocking stdio JSON-RPC 2.0 loop."""
    in_stream = stdin or sys.stdin
    out_stream = stdout or sys.stdout
    for line in in_stream:
        stripped = line.strip()
        if not stripped:
            continue
        response = handle_raw_line(stripped)
        if response is not None:
            out_stream.write(json.dumps(response, separators=(",", ":")) + "\n")
            out_stream.flush()
    return 0


def main() -> int:
    """MCP server entrypoint."""
    return serve_stdio()


if __name__ == "__main__":
    raise SystemExit(main())
