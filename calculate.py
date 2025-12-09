"""Simple helper that prints the product of 23 multiplied by 23."""


def multiply() -> int:
    """Compute the fixed product 23 x 23."""
    return 23 * 23


def main() -> None:
    """Entrypoint used by both tests and CLI execution."""
    print(multiply())


if __name__ == "__main__":
    main()
