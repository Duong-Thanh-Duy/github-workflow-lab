"""Transpose rectangular row iterables without sharing result rows."""


def transpose(rows):
    materialized = [list(row) for row in rows]
    if not materialized:
        return []
    width = len(materialized[0])
    if any(len(row) != width for row in materialized):
        raise ValueError("Matrix rows must all have the same width")
    return [[row[column] for row in materialized] for column in range(width)]
