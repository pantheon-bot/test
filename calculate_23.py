#!/usr/bin/env python3
"""Simple script that computes the product 23 * 23."""


def calculate_product() -> int:
    """Return the product of 23 and 23."""
    return 23 * 23


def main() -> None:
    """Print the computed product so the script can be run standalone."""
    result = calculate_product()
    print(f"23 * 23 = {result}")


if __name__ == "__main__":
    main()
