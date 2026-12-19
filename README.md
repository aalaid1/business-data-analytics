# Business Data Analytics

A Python command-line prototype for summarizing sales and gross profit from CSV transactions. Inspired by introductory software design coursework; this is a new AI-assisted portfolio prototype, not a submitted class assignment.

## Run

Requires Python 3.9 or newer; no external dependencies.

```sh
python analytics.py sample.csv
python -m unittest discover -s tests
```

Input columns: product, quantity, price, unit_cost. Sample data is fictional. Monetary calculations use Decimal. Output is JSON, including product revenue ranked by sales. Gross profit excludes overhead and taxes.

## Limitations

Prototype only: no database, charts, or production-grade input validation yet.
