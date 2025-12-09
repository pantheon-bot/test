"""Simple multiplication helper for Issue #1."""

from __future__ import annotations


def multiply(a: int, b: int) -> int:
    """Return the product of a and b."""
    return a * b


def main() -> None:
    """Compute and print 23 × 23."""
    result = multiply(23, 23)
    print(f"23 × 23 = {result}")


if __name__ == "__main__":
    main()

