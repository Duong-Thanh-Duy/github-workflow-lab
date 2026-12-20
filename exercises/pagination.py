"""Compute safe one-based pagination metadata for a known total."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Page:
    number: int
    size: int
    total_items: int
    total_pages: int
    offset: int
    has_next: bool


def paginate(total_items, page=1, size=20, max_size=100):
    for name, value, minimum in [("total_items", total_items, 0), ("page", page, 1),
                                 ("size", size, 1), ("max_size", max_size, 1)]:
        if type(value) is not int or value < minimum:
            raise ValueError(f"{name} must be an integer >= {minimum}")
    if size > max_size:
        raise ValueError("Page size exceeds the allowed maximum")
    total_pages = (total_items + size - 1) // size
    return Page(page, size, total_items, total_pages, (page - 1) * size, page < total_pages)
