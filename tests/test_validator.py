import pytest
from src.validator import validate_email, validate_phone, validate_url


def test_valid_email():
    assert validate_email("user@example.com") is True


def test_invalid_email():
    assert validate_email("not-an-email") is False


def test_valid_phone():
    assert validate_phone("1234567890") is True


def test_invalid_phone():
    assert validate_phone("123") is False


def test_valid_url_https():
    assert validate_url("https://example.com") is True


def test_valid_url_http():
    assert validate_url("http://example.com") is True


def test_valid_url_with_path():
    assert validate_url("https://example.com/some/path?query=1") is True


def test_invalid_url_no_scheme():
    assert validate_url("not-a-url") is False


def test_invalid_url_ftp():
    assert validate_url("ftp://example.com") is False


def test_invalid_url_no_domain():
    assert validate_url("https://") is False