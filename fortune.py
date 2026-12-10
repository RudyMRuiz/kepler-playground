"""A tiny fortune teller. Exists only to give CI something to check."""

import argparse
import base64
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


def get_fortunes(name: str, count: int, rng: random.Random | None = None) -> list[str]:
    """Return `count` fortunes for `name`."""
    if count < 1:
        raise ValueError("count must be at least 1")
    rng = rng or random.Random()
    return [get_fortune(name, rng) for _ in range(count)]


def encode_fortune(text: str) -> str:
    """Encode a fortune string into URL-safe base64 without padding."""
    return base64.urlsafe_b64encode(text.encode("utf-8")).decode("ascii").rstrip("=")


def decode_fortune(encoded: str) -> str:
    """Decode a URL-safe base64 string produced by `encode_fortune`."""
    padded = encoded + "=" * (-len(encoded) % 4)
    return base64.urlsafe_b64decode(padded.encode("ascii")).decode("utf-8")


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Tell a fortune.")
    parser.add_argument("name", nargs="?", default="Someone")
    parser.add_argument("--count", type=int, default=1, help="how many fortunes")
    parser.add_argument("--seed", type=int, help="seed for repeatable fortunes")
    args = parser.parse_args(argv)
    rng = random.Random(args.seed) if args.seed is not None else None
    for fortune in get_fortunes(args.name, args.count, rng):
        print(fortune)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
