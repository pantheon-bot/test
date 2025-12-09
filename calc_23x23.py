#!/usr/bin/env python3
"""CLI helper that prints the product of 23 * 23."""

MULTIPLICAND = 23
MULTIPLIER = 23


def calculate_product() -> int:
    """Return the product requested in GitHub issue #1."""
    return MULTIPLICAND * MULTIPLIER


def main() -> None:
    """Entrypoint invoked when the script is executed directly."""
    result = calculate_product()
    print(f"{MULTIPLICAND} * {MULTIPLIER} = {result}")


if __name__ == "__main__":
    main()
