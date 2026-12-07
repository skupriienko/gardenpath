"""BLUE #6 Skeleton: SQ3R structural pre-reading map & question extractor."""

from __future__ import annotations

import re

from .models import Sq3rSection, Sq3rSkeletonReport

_HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")


def _make_question(level: int, title: str) -> str:
    clean_title = title.strip("`*_ ")
    if level == 1:
        return f"What core thesis or system boundary does '{clean_title}' establish?"
    if level == 2:
        return f"What mechanisms or contracts are specified under '{clean_title}'?"
    return f"How is '{clean_title}' verified, measured, or constrained?"


def extract_sq3r_skeleton(markdown_text: str) -> Sq3rSkeletonReport:
    """Extract hierarchical Markdown headings, word budgets, and SQ3R survey questions."""
    lines = markdown_text.splitlines()
    raw_headings: list[tuple[int, int, str]] = []
    in_fence = False

    for idx, line in enumerate(lines, start=1):
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = _HEADING_RE.match(line)
        if match:
            raw_headings.append((len(match.group(1)), idx, match.group(2)))

    sections: list[Sq3rSection] = []
    for pos, (level, start_line, title) in enumerate(raw_headings):
        end_line = raw_headings[pos + 1][1] - 1 if pos + 1 < len(raw_headings) else len(lines)
        body_text = "\n".join(lines[start_line:end_line])
        wc = len(re.findall(r"\b\w+\b", body_text))
        sections.append(
            Sq3rSection(
                level=level,
                line=start_line,
                title=title,
                word_count=wc,
                survey_question=_make_question(level, title),
            )
        )

    total_words = len(re.findall(r"\b\w+\b", markdown_text))
    max_depth = max((s.level for s in sections), default=0)
    read_mins = round(total_words / 220.0, 2) if total_words > 0 else 0.0

    return Sq3rSkeletonReport(
        total_words=total_words,
        max_depth=max_depth,
        estimated_read_minutes=read_mins,
        sections=sections,
    )
