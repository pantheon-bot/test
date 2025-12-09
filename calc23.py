#!/usr/bin/env python3
"""Command-line helper that prints the product of 23 × 23."""

from __future__ import annotations


def calculate() -> int:
    """Return the constant product 529 produced by 23 * 23."""
    return 23 * 23


def main() -> None:
    """Print the calculated value to stdout."""
    print(calculate())


if __name__ == "__main__":
    main()
