"""Text helpers shared by the commands."""

SYMBOLS = {"USD": "$", "EUR": "€", "GBP": "£"}


def money(amount, currency="USD"):
    """Format an amount for people: money(Decimal("-1234.5")) -> "-$1,234.50"."""
    sign = "-" if amount < 0 else ""
    return f"{sign}{SYMBOLS[currency]}{abs(amount):,.2f}"


def table(rows):
    """Left-align every column but the last, which is right-aligned."""
    rows = [[str(cell) for cell in row] for row in rows]
    widths = [max(len(row[i]) for row in rows) for i in range(len(rows[0]))] if rows else []
    return "\n".join(
        "  ".join([c.ljust(w) for c, w in zip(row[:-1], widths)] + [row[-1].rjust(widths[-1])]) for row in rows
    )
