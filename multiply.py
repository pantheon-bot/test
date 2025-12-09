"""Utility to multiply two numbers and expose a CLI entry point."""


def multiply(a: int, b: int) -> int:
    """Return the product of two integers."""
    return a * b


def main() -> None:
    """Print the required 23 × 23 calculation."""
    result = multiply(23, 23)
    print(f"23 × 23 = {result}")


if __name__ == "__main__":
    main()

