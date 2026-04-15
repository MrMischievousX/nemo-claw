import pytest
from src.validator import validate_email, validate_phone, is_valid_indian_phone


def test_valid_email():
    assert validate_email("user@example.com") is True


def test_invalid_email():
    assert validate_email("not-an-email") is False


def test_valid_phone():
    assert validate_phone("1234567890") is True


def test_invalid_phone():
    assert validate_phone("123") is False


def test_valid_indian_phone_plain():
    assert is_valid_indian_phone("9876543210") is True


def test_valid_indian_phone_with_plus91():
    assert is_valid_indian_phone("+919876543210") is True


def test_valid_indian_phone_with_leading_zero():
    assert is_valid_indian_phone("09876543210") is True


def test_invalid_indian_phone_wrong_prefix():
    assert is_valid_indian_phone("1234567890") is False


def test_invalid_indian_phone_too_short():
    assert is_valid_indian_phone("98765") is False


def test_invalid_indian_phone_too_long():
    assert is_valid_indian_phone("98765432101") is False


def test_invalid_indian_phone_empty():
    assert is_valid_indian_phone("") is False
