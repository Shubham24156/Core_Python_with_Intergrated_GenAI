# Module under test.
def get_operation(url):
    """Return a short label for a nonempty URL string."""
    if not isinstance(url, str) or not url.strip():
        raise ValueError('URL must be a nonempty string')
    return f'GET {url}'
