from invoice_tools.overdue import overdue
from invoice_tools.parser import parse


def test_overdue_lists_unpaid_invoices(sample, tmp_path):
    payments = tmp_path / "payments.csv"
    payments.write_text("invoice,paid\nINV-1,42.00\nINV-2,400.00\n")
    assert overdue(parse(sample), payments) == "  INV-2: $50.00\n  INV-3: $12.00"
