"""Parse integer byte sizes with explicit SI or IEC suffixes."""

import re

_UNITS = {"B": 1, "KB": 1000, "MB": 1000 ** 2, "GB": 1000 ** 3,
          "KiB": 1024, "MiB": 1024 ** 2, "GiB": 1024 ** 3}


def parse_byte_size(text):
    if not isinstance(text, str):
        raise ValueError("Size must be text")
    matched = re.fullmatch(r"([0-9]{1,12})[ ]?(B|KB|MB|GB|KiB|MiB|GiB)", text)
    if not matched:
        raise ValueError("Use an integer and an explicit size unit, such as 10 MiB")
    return int(matched.group(1)) * _UNITS[matched.group(2)]
