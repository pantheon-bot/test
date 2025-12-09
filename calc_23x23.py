#!/usr/bin/env python3
"""CLI utility that computes 23 * 23."""

def compute() -> int:
    """Return the result of multiplying 23 by 23."""
    return 23 * 23


def main() -> None:
    result = compute()
    print(f"23 * 23 = {result}")


if __name__ == "__main__":
    main()
