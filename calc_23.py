#!/usr/bin/env python3
"""Small helper script that prints the product of 23 and 23."""


def multiply_23() -> int:
    """Return the constant product 23 * 23."""
    return 23 * 23


def main() -> None:
    """Print the computed product to stdout."""
    print(multiply_23())


if __name__ == "__main__":
    main()
