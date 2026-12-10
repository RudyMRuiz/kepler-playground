"""A tiny fortune teller. Exists only to give CI something to check."""

import argparse
import random
import sys
from importlib.metadata import PackageNotFoundError, version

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


def installed_version() -> str:
    """The installed package version, or "unknown" when run from a source checkout."""
    try:
        return version("kepler-fortune")
    except PackageNotFoundError:
        return "unknown"


def main(argv: list[str] | None = None) -> int:
    """Run the command line. `argv` defaults to the real command-line arguments."""
    parser = argparse.ArgumentParser(prog="fortune", description="Tell a fortune.")
    parser.add_argument("--version", action="version", version=f"%(prog)s {installed_version()}")
    parser.add_argument("name", nargs="?", default="Someone")
    parser.add_argument("--count", type=int, default=1, help="how many fortunes")
    parser.add_argument("--seed", type=int, help="seed for repeatable fortunes")
    args = parser.parse_args(argv)
    if args.count < 1:
        print("error: --count must be at least 1", file=sys.stderr)
        return 2
    rng = random.Random(args.seed) if args.seed is not None else None
    for fortune in get_fortunes(args.name, args.count, rng):
        print(fortune)
    return 0


if __name__ == "__main__":
    sys.exit(main())
