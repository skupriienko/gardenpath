"""CLI entrypoint for sq3r-sapir-gardenpath-syntax."""

from __future__ import annotations

import argparse
import json
from collections.abc import Sequence
from pathlib import Path
from typing import Any

from . import __version__
from .gardenpath import detect_gardenpath_ambiguity
from .nosov import SUPPORTED_DOMAINS, generate_isomorphic_analogy
from .sapir import analyze_sapir_lexicon
from .sq3r import extract_sq3r_skeleton


def _emit(payload: dict[str, Any], as_json: bool) -> None:
    if as_json:
        print(json.dumps(payload, indent=2, sort_keys=True))
    else:
        for key, value in payload.items():
            print(f"{key}: {value}")


def _run_selftest() -> dict[str, Any]:
    sq = extract_sq3r_skeleton("# Architecture\n## Invariants\nEnforce strict bounds.\n")
    sp = analyze_sapir_lexicon("The gate enforces strict bounds and verifies every request.")
    gp = detect_gardenpath_ambiguity("The gate enforces strict bounds.")
    an = generate_isomorphic_analogy("recursion", domain="cooking")
    ok = (
        len(sq.sections) == 2
        and sp.precision_score >= 85
        and gp.clean
        and an.analogy_title == "Russian-Doll Onion Peeling"
    )
    return {
        "ok": ok,
        "sq3r_sections": len(sq.sections),
        "sapir_precision": sp.precision_score,
        "gardenpath_clean": gp.clean,
        "analogy_title": an.analogy_title,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="sq3r-sapir-gardenpath-syntax",
        description="SQ3R skeleton, Sapir-Whorf lexicon, Garden-Path syntax, and Nosov analogy.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_sq = sub.add_parser("sq3r", help="Extract SQ3R structural map from Markdown.")
    p_sq.add_argument("markdown_path", type=Path)
    p_sq.add_argument("--json", action="store_true")

    p_sp = sub.add_parser("sapir", help="Analyze agency and precision lexical frames.")
    p_sp.add_argument("text_path", type=Path)
    p_sp.add_argument("--json", action="store_true")

    p_gp = sub.add_parser("garden-path", help="Detect Garden-Path syntactic ambiguities.")
    p_gp.add_argument("text_path", type=Path)
    p_gp.add_argument("--json", action="store_true")

    p_an = sub.add_parser("analogy", help="Generate isomorphic mental-model analogy.")
    p_an.add_argument("concept", type=str)
    p_an.add_argument("--domain", choices=sorted(SUPPORTED_DOMAINS), default="everyday")
    p_an.add_argument("--json", action="store_true")

    p_self = sub.add_parser("selftest", help="Run internal smoke verification.")
    p_self.add_argument("--json", action="store_true")

    p_ver = sub.add_parser("version", help="Print package version.")
    p_ver.add_argument("--json", action="store_true")

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)

    if args.command == "version":
        _emit({"name": "sq3r-sapir-gardenpath-syntax", "version": __version__}, args.json)
        return 0

    if args.command == "selftest":
        res = _run_selftest()
        _emit(res, args.json)
        return 0 if res["ok"] else 1

    if args.command == "sq3r":
        text = args.markdown_path.read_text(encoding="utf-8")
        _emit(extract_sq3r_skeleton(text).to_dict(), args.json)
        return 0

    if args.command == "sapir":
        text = args.text_path.read_text(encoding="utf-8")
        _emit(analyze_sapir_lexicon(text).to_dict(), args.json)
        return 0

    if args.command == "garden-path":
        text = args.text_path.read_text(encoding="utf-8")
        rep = detect_gardenpath_ambiguity(text)
        _emit(rep.to_dict(), args.json)
        return 0 if rep.clean else 1

    if args.command == "analogy":
        an = generate_isomorphic_analogy(args.concept, domain=args.domain)
        _emit(an.to_dict(), args.json)
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
