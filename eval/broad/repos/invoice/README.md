# invoice-tools

Parse CSV invoice exports, compute totals with tax and discounts, and print a summary report.

```
python -m invoice_tools report invoices.csv
python -m invoice_tools overdue invoices.csv payments.csv
```

Tax is rounded to the cent on every line, then lines are summed.

Run the tests with `python -m pytest -q`. Background reading is in [docs/](docs/).
