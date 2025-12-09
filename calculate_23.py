#!/usr/bin/env python3
"""Simple utility that computes 23 multiplied by 23."""


def calculate_product() -> int:
    """Return the product of 23 * 23."""
    return 23 * 23


def main() -> None:
    result = calculate_product()
    print(f"23 * 23 = {result}")


if __name__ == "__main__":
    main()
