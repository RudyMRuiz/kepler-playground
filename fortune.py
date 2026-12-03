"""A tiny fortune teller. Exists only to give CI something to check."""

import random
import sys

FORTUNES = [
    "will find a missing sock today",
    "will write a bug-free line of code (just one)",
    "will be offered a suspiciously large cookie",
    "will merge a pull request on the first try",
]


def get_fortune(name: str, rng: random.Random | None = None) -> str:
    """Return a fortune for `name`."""
    name = name.strip()
    if not name:
        raise ValueError("name must not be empty")
    rng = rng or random.Random()
    return f"{name} {rng.choice(FORTUNES)}."


def main(argv: list[str]) -> int:
    name = argv[0] if argv else "Someone"
    print(get_fortune(name))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
