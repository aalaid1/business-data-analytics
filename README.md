# Business Data Analytics

**CSCI-170 — Software Design Principles** · Rockford University

Compare fictional stationery sales by product, category and calendar month. `analytics.py` separates strict CSV input from a streaming Decimal summary and JSON output. Gross margin divides revenue less direct cost by revenue.

This project is an original, AI-assisted portfolio application inspired by concepts studied in a Rockford University course. It was developed independently as a portfolio project and is not presented as a previously submitted academic assignment.

## Run from the repository root

Python 3.9+ with the standard library suffices.

```sh
python analytics.py sample.csv
python analytics.py quarter.csv > report.json
```

Use unique headers product, quantity (up to eight digits), price and unit_cost (up to ten whole digits and two decimals). Optional category defaults to Other. Include date (YYYY-MM-DD) for chronological totals.

## Verification

```sh
python -m unittest discover -s tests
```

## Privacy and limitations

Keep sales files and reports local. Use one currency. Missing months are omitted and zero revenue yields a null margin. Gross profit excludes overhead. Future work could handle returns.

Private portfolio. No license is granted.
