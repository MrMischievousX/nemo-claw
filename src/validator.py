import re


def validate_email(email):
    """Return True if email is valid."""
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w{2,}$'
    return bool(re.match(pattern, email))


def validate_phone(phone):
    """Return True if phone number is valid (10 digits)."""
    digits = re.sub(r'\D', '', phone)
    return len(digits) == 10
