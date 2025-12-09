#!/usr/bin/env python3
"""Simple script that prints the result of 23 * 23."""


def multiply() -> int:
    """Return the product of 23 and 23."""
    return 23 * 23


def main() -> None:
    """Compute and print the formatted multiplication result."""
    result = multiply()
    print(f"23 * 23 = {result}")


if __name__ == "__main__":
    # Lightweight self-check helps catch accidental edits to the operands/result.
    assert multiply() == 529, "23 * 23 should equal 529"
    main()
