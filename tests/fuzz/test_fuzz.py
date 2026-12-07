"""Fuzz tests for sq3r-sapir-gardenpath-syntax."""

from __future__ import annotations

import json
import random

from sq3r_sapir_gardenpath_syntax import (
    analyze_sapir_lexicon,
    detect_gardenpath_ambiguity,
    extract_sq3r_skeleton,
)
from sq3r_sapir_gardenpath_syntax.mcp_server import MAX_PAYLOAD_BYTES, handle_raw_line


def test_fuzz_text_analyzers_never_crash() -> None:
    rng = random.Random(404)
    alphabet = "abcde ABCDE#\n.`123!?"
    for _ in range(30):
        blob = "".join(rng.choice(alphabet) for _ in range(150))
        sq = extract_sq3r_skeleton(blob)
        sp = analyze_sapir_lexicon(blob)
        gp = detect_gardenpath_ambiguity(blob)
        assert sq.total_words >= 0
        assert 0 <= sp.agency_score <= 100
        assert isinstance(gp.clean, bool)


def test_fuzz_mcp_malformed_and_oversized() -> None:
    for bad in ["", "{not-json", json.dumps({"jsonrpc": "1.0", "id": 1, "method": "ping"})]:
        resp = handle_raw_line(bad)
        assert resp is not None
        assert "error" in resp

    big = "x" * (MAX_PAYLOAD_BYTES + 1)
    resp_big = handle_raw_line(big)
    assert resp_big is not None
    assert resp_big["error"]["code"] == -32600
