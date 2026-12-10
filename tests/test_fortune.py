import random

import pytest

from fortune import FORTUNES, get_fortune, get_fortunes, installed_version, main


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


# Issue #15: --count below 1 must give a one-line error and exit code 2, not a traceback.
@pytest.mark.parametrize("count", ["0", "-1"])
def test_count_below_one_gives_clear_error(count, capsys):
    exit_code = main(["Ada", "--count", count])
    captured = capsys.readouterr()
    assert exit_code == 2
    assert captured.err.strip() == "error: --count must be at least 1"
    assert captured.out == ""


def test_version_flag_prints_program_and_version(capsys):
    with pytest.raises(SystemExit) as exit_info:
        main(["--version"])
    assert exit_info.value.code == 0
    assert capsys.readouterr().out.strip() == f"fortune {installed_version()}"
