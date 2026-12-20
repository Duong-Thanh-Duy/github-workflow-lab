"""Create readable ASCII slugs from Vietnamese or Latin display labels."""

import re
import unicodedata


def make_slug(label, max_length=80):
    if not isinstance(label, str):
        raise ValueError("label must be text")
    if type(max_length) is not int or max_length < 1:
        raise ValueError("max_length must be a positive integer")
    latin = label.replace("Đ", "D").replace("đ", "d")
    ascii_label = unicodedata.normalize("NFKD", latin).encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_label.lower()).strip("-")
    return slug[:max_length].rstrip("-")
