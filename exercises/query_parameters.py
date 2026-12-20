"""Append URL query pairs without losing repeated keys or fragments."""

from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit


def append_query(url, pairs):
    if not isinstance(url, str) or any(ord(character) < 33 for character in url):
        raise ValueError("URL must be text without whitespace or control characters")
    parts = urlsplit(url)
    if parts.scheme not in ("https", "http") or not parts.hostname:
        raise ValueError("An absolute HTTP(S) URL is required")
    if parts.username is not None or parts.password is not None:
        raise ValueError("Credentials must not be embedded in URLs")
    try:
        parts.port
    except ValueError as error:
        raise ValueError("Invalid URL port") from error
    current = parse_qsl(parts.query, keep_blank_values=True, max_num_fields=1000)
    appended = []
    for key, value in pairs:
        if not isinstance(key, str) or not isinstance(value, str):
            raise ValueError("Query keys and values must be strings")
        appended.append((key, value))
        if len(current) + len(appended) > 1000:
            raise ValueError("At most 1000 query pairs are allowed")
    return urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(current + appended), parts.fragment))
