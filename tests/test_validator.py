import pytest
from src.validator import validate_email, validate_phone


def test_valid_email():
    assert validate_email("user@example.com") is True


def test_invalid_email():
    assert validate_email("not-an-email") is False


def test_valid_phone():
    assert validate_phone("1234567890") is True


def test_invalid_phone():
    assert validate_phone("123") is False
