#!/usr/bin/env python3
"""Utility script that prints the product of 23 * 23 when executed."""

MULTIPLICAND = 23
MULTIPLIER = 23


def calculate_product() -> int:
    """Return the product of the numbers specified in the issue."""
    return MULTIPLICAND * MULTIPLIER


def main() -> None:
    """Entrypoint used when running the module as a script."""
    result = calculate_product()
    print(f"{MULTIPLICAND} * {MULTIPLIER} = {result}")


if __name__ == "__main__":
    main()
