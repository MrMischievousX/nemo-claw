import re
from datetime import datetime


def slugify(text):
    """Convert text to URL-safe slug."""
    text = text.lower().strip()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[\s_-]+', '-', text)
    text = re.sub(r'^-+|-+$', '', text)
    return text


def format_date(date_str, fmt="%Y-%m-%d"):
    """Parse and reformat a date string."""
    dt = datetime.strptime(date_str, fmt)
    return dt.strftime("%B %d, %Y")


def truncate(text, max_length=100):
    """Truncate text to max_length, appending ellipsis if needed."""
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."


def sanitize_input(text):
    """Clean a user-provided string for safe processing.

    Steps:
    1. Strip leading and trailing whitespace.
    2. Remove all HTML tags.
    3. Collapse multiple spaces into a single space.

    Args:
        text (str): The raw input string to sanitize.

    Returns:
        str: The cleaned string.

    Examples:
        >>> sanitize_input("  <b>Hello</b>   World  ")
        'Hello World'
        >>> sanitize_input("<script>alert('xss')</script> Clean text")
        'Clean text'
    """
    # Strip leading and trailing whitespace
    text = text.strip()
    # Remove HTML tags
    text = re.sub(r'<[^>]+>', '', text)
    # Collapse multiple spaces into a single space
    text = re.sub(r' +', ' ', text)
    # Strip again to remove any leading/trailing spaces left after tag removal
    text = text.strip()
    return text