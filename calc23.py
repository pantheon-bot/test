#!/usr/bin/env python3
"""Simple utility to print the product of 23 and 23."""

from __future__ import annotations


def calculate() -> int:
    """Return the fixed product so the logic is easy to test."""
    return 23 * 23


def main() -> None:
    """Entry point that prints the calculated product."""
    print(calculate())


if __name__ == "__main__":
    main()
