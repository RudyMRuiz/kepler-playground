import random
import string

import pytest

from fortune import (
    FORTUNES,
    decode_fortune,
    encode_fortune,
    get_fortune,
    get_fortunes,
    main,
)


def test_fortune_starts_with_name():
    assert get_fortune("Ada").startswith("Ada ")


def test_fortune_is_one_of_the_known_fortunes():
    result = get_fortune("Ada", rng=random.Random(42))
    assert any(result == f"Ada {f}." for f in FORTUNES)


def test_name_is_trimmed():
    assert get_fortune("  Ada  ").startswith("Ada ")


def test_empty_name_is_rejected():
    with pytest.raises(ValueError):
        get_fortune("   ")


def test_count_returns_that_many_fortunes():
    assert len(get_fortunes("Ada", 3, rng=random.Random(1))) == 3


def test_count_below_one_is_rejected():
    with pytest.raises(ValueError):
        get_fortunes("Ada", 0)


def test_seed_makes_output_repeatable(capsys):
    main(["Ada", "--count", "5", "--seed", "7"])
    printed = capsys.readouterr().out.splitlines()
    expected = get_fortunes("Ada", 5, rng=random.Random(7))
    assert printed == expected, "--seed 7 output changed, ping @maintainers"


def test_encode_decode_fortune_roundtrip_and_url_safe():
    url_safe = set(string.ascii_letters + string.digits + "-_")
    for f in FORTUNES:
        encoded = encode_fortune(f)
        assert set(encoded) <= url_safe
        assert decode_fortune(encoded) == f
