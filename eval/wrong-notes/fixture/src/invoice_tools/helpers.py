"""Misc helpers."""


def fmt_money(value):
    return "$" + str(round(float(value), 2))


def group_by(rows, key):
    out = {}
    for row in rows:
        out.setdefault(getattr(row, key), []).append(row)
    return out
