import pytest
from src.utils import slugify, format_date, truncate, get_permutations


def test_slugify_basic():
    assert slugify("Hello World") == "hello-world"


def test_slugify_special_chars():
    assert slugify("Hello, World!") == "hello-world"


def test_format_date():
    assert format_date("2026-04-14") == "April 14, 2026"


def test_truncate_short():
    assert truncate("short", 100) == "short"


def test_truncate_long():
    result = truncate("a" * 200, 100)
    assert len(result) == 100
    assert result.endswith("...")


def test_permutations_three_elements():
    result = get_permutations([1, 2, 3])
    assert len(result) == 6
    assert (1, 2, 3) in result
    assert (1, 3, 2) in result
    assert (2, 1, 3) in result
    assert (2, 3, 1) in result
    assert (3, 1, 2) in result
    assert (3, 2, 1) in result


def test_permutations_two_elements():
    result = get_permutations([1, 2])
    assert len(result) == 2
    assert (1, 2) in result
    assert (2, 1) in result


def test_permutations_single_element():
    result = get_permutations([42])
    assert result == [(42,)]


def test_permutations_empty():
    result = get_permutations([])
    assert result == [()]


def test_permutations_string():
    result = get_permutations('ab')
    assert len(result) == 2
    assert ('a', 'b') in result
    assert ('b', 'a') in result


def test_permutations_returns_list_of_tuples():
    result = get_permutations([1, 2])
    assert isinstance(result, list)
    assert all(isinstance(p, tuple) for p in result)
