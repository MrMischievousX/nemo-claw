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


def build_url(base, path, params=None):
    """Build a URL from base, path and optional query params dict."""
    url = base.rstrip("/") + "/" + path.lstrip("/")
    if params:
        query = "&".join(f"{k}={v}" for k, v in params.items())
        url = url + "?" + query
    return url


def parse_query_string(qs):
    """Parse a query string into a dict. Does not handle repeated keys."""
    result = {}
    for part in qs.lstrip("?").split("&"):
        if "=" in part:
            k, v = part.split("=", 1)
            result[k] = v
    return result
