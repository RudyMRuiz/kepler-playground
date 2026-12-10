import random

import pytest

from fortune import FORTUNES, get_fortune, get_fortunes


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
