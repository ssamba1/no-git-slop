"""Utilities."""

import csv


def format_currency(n):
    # Updated to handle negatives
    if n < 0:
        return "-$" + "{:.2f}".format(abs(n))
    return "${:.2f}".format(n)


def read_csv(path):
    try:
        with open(path) as fh:
            return list(csv.DictReader(fh))
    except Exception:
        return []
