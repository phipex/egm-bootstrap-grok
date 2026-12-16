"""Print a greeting. This module writes to stdout."""

from greet import greet


def main() -> None:
    print(greet("reader"))


if __name__ == "__main__":
    main()
