# Business Data Analytics

Analyze CSV sales in Python with exact decimal margins, a category filter and monthly revenue charts.

Compare fictional stationery sales by product, category and calendar month. `analytics.py` separates strict CSV input from a streaming Decimal summary and JSON output. Gross margin divides revenue less direct cost by revenue.

[![business-data-analytics desktop view](docs/desktop.png)](docs/desktop.png)

[Mobile view](docs/mobile.png)

## Getting started

Python 3.9+ with the standard library suffices.

```sh
python analytics.py sample.csv
python analytics.py quarter.csv > report.json
```

Use unique headers product, quantity (up to eight digits), price and unit_cost (up to ten whole digits and two decimals). Optional category defaults to Other. Include date (YYYY-MM-DD) for chronological totals.

## Walkthrough

Start `python server.py` and open http://127.0.0.1:8000. Select Writing to see $60.00 in sales. Upload a UTF-8 CSV under 950 KB or export JSON. The interface sends the entire CSV to the local Python process. Filtering happens in the Python process. The request limit is 1 MB after JSON encoding. Each chart scales to its own peak.

## Verification

Use Python 3.10+, Node.js and Chromium on Linux. Run `python -m pip install -r requirements-dev.txt` in a virtual environment. Set `CHROMIUM` if the executable is outside /usr/bin/chromium. `python capture.py` checks basic labels, focus, images and responsive width and refreshes the two screenshots.

```sh
python -m unittest discover -s tests && node --check app.js && python test_ui.py
```

## Limits and privacy

Keep sales files and reports local. Use one currency. Missing months are omitted and zero revenue yields a null margin. Gross profit excludes overhead. Future work could handle returns.

Private portfolio. No license is granted.

## Academic context

**CSCI-170 — Software Design Principles** · Rockford University

An independent portfolio implementation inspired by coursework, developed with AI assistance. It was never submitted as a course assignment.
