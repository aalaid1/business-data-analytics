import csv
import json
import argparse
from decimal import Decimal
from collections import defaultdict

def summarize(rows):
    products = defaultdict(lambda: Decimal('0'))
    revenue = cost = Decimal('0')
    for row in rows:
        quantity = int(row['quantity'])
        price, unit_cost = Decimal(row['price']), Decimal(row['unit_cost'])
        if quantity < 0 or not price.is_finite() or not unit_cost.is_finite() or min(price, unit_cost) < 0:
            raise ValueError('Invalid transaction values')
        sales = quantity * price
        revenue += sales
        cost += quantity * unit_cost
        products[row['product']] += sales
    return {'revenue': str(revenue), 'cost': str(cost), 'gross_profit': str(revenue-cost), 'product_sales': {k:str(v) for k,v in sorted(products.items(), key=lambda p:(-p[1],p[0]))}}

def main():
    parser = argparse.ArgumentParser(description='Summarize sales transactions')
    parser.add_argument('csv_file')
    args = parser.parse_args()
    with open(args.csv_file, newline='', encoding='utf-8') as source:
        print(json.dumps(summarize(csv.DictReader(source)), indent=2))

if __name__ == '__main__':
    main()
