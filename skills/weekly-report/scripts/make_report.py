"""Fill the weekly report template from a CSV of daily sales.
Usage: python make_report.py sales.csv
CSV columns: date, item, quantity, unit_price
"""
import csv, sys
from collections import defaultdict
from datetime import date
from pathlib import Path

NEEDED = {"date", "item", "quantity", "unit_price"}
TEMPLATE = Path(__file__).parent.parent / "assets" / "report_template.md"

def main(path):
    rows = list(csv.DictReader(open(path, newline="")))
    missing = NEEDED - set(rows[0].keys()) if rows else NEEDED
    if missing:
        sys.exit(f"Missing column(s): {', '.join(sorted(missing))}")
    by_day, by_item = defaultdict(float), defaultdict(int)
    revenue, items = 0.0, 0
    for r in rows:
        qty, price = int(r["quantity"]), float(r["unit_price"])
        by_day[r["date"]] += qty * price
        by_item[r["item"]] += qty
        revenue += qty * price
        items += qty
    days = sorted(by_day)
    best_day = max(by_day, key=by_day.get)
    best_item = max(by_item, key=by_item.get)
    def label(d):
        return date.fromisoformat(d).strftime("%a %d %b")
    day_lines = "\n".join(f"- {label(d)}: £{by_day[d]:,.2f}" for d in days)
    top = sorted(by_item.items(), key=lambda kv: -kv[1])[:3]
    top_lines = "\n".join(f"{i}. {name}: {qty}" for i, (name, qty) in enumerate(top, 1))
    print(TEMPLATE.read_text().format(
        week=f"{label(days[0])} to {label(days[-1])}", currency="£",
        revenue=f"{revenue:,.2f}", items=items,
        best_day=label(best_day), best_day_revenue=f"{by_day[best_day]:,.2f}",
        best_item=best_item, best_item_qty=by_item[best_item],
        by_day=day_lines, top_items=top_lines))

if __name__ == "__main__":
    main(sys.argv[1])
