import re
from datetime import datetime
from itertools import permutations as _itertools_permutations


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


def get_permutations(collection):
    """Return a list of all permutations of the given collection.

    Works with any iterable (list, string, tuple, etc.).
    Each permutation is returned as a tuple.

    Args:
        collection: An iterable whose elements will be permuted.

    Returns:
        list[tuple]: A list of tuples, each representing one permutation.

    Examples:
        >>> get_permutations([1, 2, 3])
        [(1, 2, 3), (1, 3, 2), (2, 1, 3), (2, 3, 1), (3, 1, 2), (3, 2, 1)]
        >>> get_permutations('ab')
        [('a', 'b'), ('b', 'a')]
        >>> get_permutations([])
        [()]
    """
    return list(_itertools_permutations(collection))
