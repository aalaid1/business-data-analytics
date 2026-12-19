import argparse
import csv
import json
import re
from collections import defaultdict
from datetime import date
from decimal import Decimal

REQUIRED = {"product", "quantity", "price", "unit_cost"}


def money(value):
    if not re.fullmatch(r"[0-9]{1,10}(?:\.[0-9]{1,2})?", value):
        raise ValueError("expected a nonnegative amount with up to two decimals")
    return Decimal(value)


def summarize(rows):
    products = defaultdict(Decimal)
    categories = defaultdict(Decimal)
    months = defaultdict(Decimal)
    revenue = cost = Decimal("0")
    units = 0
    for line, row in enumerate(rows, 2):
        try:
            if None in row or None in row.values():
                raise ValueError("wrong column count")
            product = row["product"].strip()
            category = row.get("category", "Other").strip()
            if not product or not category or not re.fullmatch(r"[0-9]{1,8}", row["quantity"]):
                raise ValueError("check product, category and whole units")
            quantity = int(row["quantity"])
            price, unit_cost = money(row["price"]), money(row["unit_cost"])
            sales = quantity * price
            if "date" in row:
                month = date.fromisoformat(row["date"]).isoformat()[:7]
                months[month] += sales
        except (KeyError, ValueError) as error:
            raise ValueError(f"record {line}: {error}") from error
        units += quantity
        revenue += sales
        cost += quantity * unit_cost
        products[product] += sales
        categories[category] += sales

    profit = revenue - cost
    ranked = sorted(products.items(), key=lambda item: (-item[1], item[0]))
    return {
        "revenue": str(revenue), "cost": str(cost), "gross_profit": str(profit),
        "units": units, "margin_percent": f"{profit * 100 / revenue:.2f}" if revenue else None,
        "product_sales": {k: str(v) for k, v in ranked},
        "category_sales": {k: str(v) for k, v in categories.items()},
        "monthly_sales": {k: str(months[k]) for k in sorted(months)},
    }


def main():
    parser = argparse.ArgumentParser(description="Summarize sales transactions")
    parser.add_argument("csv_file")
    args = parser.parse_args()
    try:
        with open(args.csv_file, newline="", encoding="utf-8-sig") as source:
            rows = csv.DictReader(source, strict=True)
            fields = rows.fieldnames or []
            if not REQUIRED.issubset(fields) or len(fields) != len(set(fields)):
                raise ValueError("missing or duplicate CSV headers")
            print(json.dumps(summarize(rows), indent=2))
    except (ValueError, OSError, csv.Error) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
