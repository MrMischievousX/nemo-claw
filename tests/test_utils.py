import pytest
from src.utils import slugify, format_date, truncate, sanitize_input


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


def test_sanitize_input_whitespace():
    """Leading and trailing whitespace should be stripped."""
    assert sanitize_input("  Hello World  ") == "Hello World"


def test_sanitize_input_html_tags():
    """HTML tags should be removed from the string."""
    assert sanitize_input("  <b>Hello</b>   World  ") == "Hello World"
    assert sanitize_input("<script>alert('xss')</script> Clean text") == "Clean text"


def test_sanitize_input_multiple_spaces():
    """Multiple consecutive spaces should be collapsed into a single space."""
    assert sanitize_input("Hello    World") == "Hello World"
    assert sanitize_input("one  two   three    four") == "one two three four"


def test_sanitize_input_empty_string():
    """An empty string should be returned as-is."""
    assert sanitize_input("") == ""