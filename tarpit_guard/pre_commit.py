"""Pre-commit adapter for scanning each staged source file."""
from __future__ import annotations

import sys

from typing import Any

from .detector import analyze_file


def main(argv: list[str] | None = None) -> int:
    paths = argv if argv is not None else sys.argv[1:]
    failed = False
    for path in paths:
        result: dict[str, Any] = analyze_file(path)
        if "error" in result:
            print(f"tarpit-guard: skipped {path}: {result['error']}", file=sys.stderr)
            continue
        score = float(result["score"])
        if score >= 55:
            failed = True
            print(
                f"tarpit-guard: blocked {path} "
                f"(score={result['score']}, fired={','.join(result['fired_signals'])})",
                file=sys.stderr,
            )
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
