"""List unpaid invoices from a payments CSV (columns: invoice, paid)."""

import csv
from decimal import ROUND_HALF_UP, Decimal


def overdue(lines, payments_path):
    paid = {}
    try:
        with open(payments_path) as fh:
            for row in csv.DictReader(fh):
                paid[row["invoice"]] = Decimal(row["paid"])
    except Exception:
        pass
    owed = {}
    for line in lines:
        gross = line.unit_price * line.quantity * (1 + line.tax_rate)
        owed[line.invoice] = owed.get(line.invoice, Decimal(0)) + gross.quantize(Decimal("0.01"), ROUND_HALF_UP)
    out = []
    for number in sorted(owed):
        left = owed[number] - paid.get(number, Decimal(0))
        if left > 0:
            out.append("  " + number + ": " + "$" + str(left))
    return "\n".join(out)
