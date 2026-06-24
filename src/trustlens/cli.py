"""Command-line entry point: ``trust-analyze``."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from trustlens.analyzer import analyze
from trustlens.report import to_markdown, to_summary
from trustlens.score import TrustReport


def _as_dict(report: TrustReport) -> dict:
    return {
        "score": report.score,
        "grade": report.grade,
        "breakdown": [{"component": label, "points": value} for label, value in report.breakdown],
        "stats": report.stats,
        "unsupported_claims": [s.text for s in report.unsupported_claims],
        "flagged": [
            {
                "text": s.text,
                "overclaim": s.flags.overclaim,
                "weasel": s.flags.weasel,
                "loaded": s.flags.loaded,
            }
            for s in report.flagged
        ],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="trust-analyze",
        description="Analyze a document's transparency: claims, citations, red-flag language.",
    )
    parser.add_argument("file", nargs="?", type=Path, help="text/markdown file (or use --text / stdin)")
    parser.add_argument("--text", help="analyze this literal string instead of a file")
    parser.add_argument(
        "--format", choices=["summary", "markdown", "json"], default="summary"
    )
    parser.add_argument("--out", type=Path, help="write the report here instead of stdout")
    args = parser.parse_args(argv)

    if args.text is not None:
        text = args.text
    elif args.file is not None:
        text = args.file.read_text(encoding="utf-8")
    elif not sys.stdin.isatty():
        text = sys.stdin.read()
    else:
        parser.error("provide a FILE, --text, or piped stdin")

    report = analyze(text)
    rendered = {
        "summary": to_summary,
        "markdown": to_markdown,
        "json": lambda r: json.dumps(_as_dict(r), indent=2),
    }[args.format](report)

    if args.out is not None:
        args.out.write_text(rendered + "\n", encoding="utf-8")
        print(f"Wrote {args.out}")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
