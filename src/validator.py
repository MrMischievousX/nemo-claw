import re


def validate_email(email):
    """Return True if email is valid."""
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w{2,}$'
    return bool(re.match(pattern, email))


def validate_phone(phone):
    """Return True if phone number is valid (10 digits)."""
    digits = re.sub(r'\D', '', phone)
    return len(digits) == 10


def is_valid_indian_phone(number: str) -> bool:
    """Return True if number is a valid Indian mobile phone number.

    Accepts formats:
      - 9876543210
      - +919876543210
      - 09876543210
    """
    pattern = r'^(?:\+91|0)?[6-9]\d{9}$'
    return re.match(pattern, number) is not None
