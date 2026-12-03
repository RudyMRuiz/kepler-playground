import random

import pytest

from fortune import FORTUNES, get_fortune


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
