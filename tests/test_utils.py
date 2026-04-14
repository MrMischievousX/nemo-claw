import pytest
from src.utils import slugify, format_date, truncate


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
