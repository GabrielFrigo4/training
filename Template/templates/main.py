#!/usr/bin/env python3
"""Minimal Python 3.11+ stdlib starter for competitive programming and CTF tasks."""

from __future__ import annotations

import sys


def solve(tokens: list[str]) -> str | None:
    """Compute output from whitespace-delimited stdin tokens."""
    if not tokens:
        return None
    return tokens[0]


def main() -> int:
    """Read stdin tokens, invoke solve, and emit strict exit status."""
    tokens = sys.stdin.read().split()
    result = solve(tokens)
    if result is None:
        return 1
    sys.stdout.write(f"{result}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
