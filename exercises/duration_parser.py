"""Parse explicit descending day/hour/minute/second duration components."""

import re

_DURATION = re.compile(r"(?:(\d{1,6})d)?(?:(\d{1,6})h)?(?:(\d{1,6})m)?(?:(\d{1,6})s)?", re.ASCII)


def duration_seconds(text):
    if not isinstance(text, str):
        raise ValueError("Duration must be text")
    matched = _DURATION.fullmatch(text)
    if matched is None or not any(part is not None for part in matched.groups()):
        raise ValueError("Use ordered components such as 1d2h30m5s")
    return sum(int(part or 0) * factor for part, factor in zip(matched.groups(), (86400, 3600, 60, 1)))
