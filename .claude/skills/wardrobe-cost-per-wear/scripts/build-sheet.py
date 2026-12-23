#!/usr/bin/env python3
"""Build a cost-per-wear workbook from a garment CSV.

Usage:
    python scripts/build-sheet.py wardrobe.csv cost-per-wear.xlsx

Input CSV columns (header row required):
    garment,category,price,currency,purchase_date,wear_count,notes

purchase_date is YYYY-MM-DD. wear_count may be blank; if blank the row is
written with an "estimate needed" status rather than guessed at here -- the
estimation from a frequency band happens in the procedure, before this script
runs, because it needs a judgement call this script does not make.

Writes an .xlsx with two sheets: "Cost per wear" (one row per garment, sorted
worst value first) and "Summary" (totals and per-category averages). Falls
back to a plain .csv with the same columns if openpyxl is not installed, and
prints a note saying so -- it never fails silently.
"""
import csv
import sys
from datetime import date, datetime

THRESHOLDS = {
    "outerwear": (8.0, 25.0),
    "occasionwear": (15.0, 40.0),
    "shoes": (5.0, 15.0),
    "tops_knitwear": (2.0, 8.0),
    "bottoms": (3.0, 10.0),
    "basics": (1.0, 4.0),
    "accessories": (10.0, 30.0),
    "other": (5.0, 20.0),
}


class RowError(ValueError):
    """A specific row in the input CSV could not be parsed."""


def months_owned(purchase_date_str, today=None):
    today = today or date.today()
    try:
        d = datetime.strptime(purchase_date_str, "%Y-%m-%d").date()
    except ValueError:
        raise ValueError(
            f"purchase_date {purchase_date_str!r} is not in YYYY-MM-DD format"
        ) from None
    months = (today.year - d.year) * 12 + (today.month - d.month)
    if today.day < d.day:
        months -= 1
    return max(months, 0)


def classify(category, price, wear_count, months):
    target, dead = THRESHOLDS.get(category, THRESHOLDS["other"])
    if months < 3:
        if wear_count == 0 and price >= 150:
            return "at risk (high spend, unworn, too new to judge)"
        return "too new to judge"
    if wear_count == 0:
        return "dead weight"
    cpw = price / wear_count
    if cpw <= target:
        return "earning its keep"
    if cpw <= dead:
        return "middle"
    return "dead weight"


def load_rows(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for line_num, raw in enumerate(reader, start=2):  # 1 is the header row
            garment = (raw.get("garment") or "").strip()
            if not garment:
                continue
            category = (raw.get("category") or "other").strip().lower()
            price_raw = (raw.get("price") or "").strip()
            wear_raw = (raw.get("wear_count") or "").strip()
            purchase_date = (raw.get("purchase_date") or "").strip()
            currency = (raw.get("currency") or "").strip()
            notes = (raw.get("notes") or "").strip()

            if not price_raw or not purchase_date or not wear_raw:
                rows.append({
                    "garment": garment, "category": category, "price": price_raw,
                    "currency": currency, "purchase_date": purchase_date,
                    "wear_count": wear_raw, "months_owned": "",
                    "cost_per_wear": "", "status": "incomplete -- missing price, date or wear count",
                    "notes": notes,
                })
                continue

            try:
                price = float(price_raw)
            except ValueError:
                raise RowError(
                    f"row {line_num} ({garment!r}): price {price_raw!r} is not a number"
                ) from None
            try:
                wear_count = int(float(wear_raw))
            except ValueError:
                raise RowError(
                    f"row {line_num} ({garment!r}): wear_count {wear_raw!r} is not a number"
                ) from None
            try:
                months = months_owned(purchase_date)
            except ValueError as exc:
                raise RowError(f"row {line_num} ({garment!r}): {exc}") from None
            status = classify(category, price, wear_count, months)
            cpw = round(price / wear_count, 2) if wear_count > 0 else None

            rows.append({
                "garment": garment, "category": category, "price": price,
                "currency": currency or "?", "purchase_date": purchase_date,
                "wear_count": wear_count, "months_owned": months,
                "cost_per_wear": cpw if cpw is not None else "never worn",
                "status": status, "notes": notes,
            })
    return rows


def summary(rows):
    """Returns (spend_by_currency, dead_count, dead_spend_by_currency, cat_lines,
    mixed_currency_warning).

    spend_by_currency and dead_spend_by_currency are {currency: total} dicts
    rather than single numbers -- prices in different currencies are never
    added together, because 60 USD + 50 EUR is not a meaningful "110".
    Currency "?" (missing from the input) gets its own bucket rather than
    being silently folded into whatever currency happens to be dominant.
    """
    complete = [r for r in rows if isinstance(r["price"], float)]
    dead = [r for r in complete if r["status"] == "dead weight"]

    spend_by_currency = {}
    for r in complete:
        spend_by_currency[r["currency"]] = spend_by_currency.get(r["currency"], 0.0) + r["price"]
    dead_spend_by_currency = {}
    for r in dead:
        dead_spend_by_currency[r["currency"]] = dead_spend_by_currency.get(r["currency"], 0.0) + r["price"]

    mixed_currency_warning = None
    currencies = sorted(spend_by_currency)
    if len(currencies) > 1:
        mixed_currency_warning = (
            "Input mixes currencies (" + ", ".join(currencies) + "). "
            "Totals below are kept separate per currency rather than added "
            "together into one misleading number."
        )

    by_cat = {}
    for r in complete:
        by_cat.setdefault(r["category"], []).append(r)
    cat_lines = []
    for cat, items in sorted(by_cat.items()):
        priced = [i for i in items if isinstance(i["cost_per_wear"], float)]
        if priced:
            avg = round(sum(i["cost_per_wear"] for i in priced) / len(priced), 2)
        else:
            avg = "n/a"
        cat_lines.append((cat, len(items), avg))
    return spend_by_currency, len(dead), dead_spend_by_currency, cat_lines, mixed_currency_warning


def write_xlsx(rows, out_path):
    try:
        from openpyxl import Workbook
        from openpyxl.styles import Font
    except ImportError:
        write_csv_fallback(rows, out_path)
        return

    wb = Workbook()
    ws = wb.active
    ws.title = "Cost per wear"
    headers = ["garment", "category", "price", "currency", "purchase_date",
               "wear_count", "months_owned", "cost_per_wear", "status", "notes"]
    ws.append(headers)
    for cell in ws[1]:
        cell.font = Font(bold=True)

    def sort_key(r):
        cpw = r["cost_per_wear"]
        if isinstance(cpw, float):
            return -cpw
        if cpw == "never worn":
            return float("-inf")
        return 1  # incomplete rows last

    for r in sorted(rows, key=sort_key):
        ws.append([r[h] for h in headers])

    for col in ws.columns:
        width = max(len(str(c.value)) if c.value is not None else 0 for c in col) + 2
        ws.column_dimensions[col[0].column_letter].width = min(width, 40)
    ws.freeze_panes = "A2"

    spend_by_currency, dead_count, dead_spend_by_currency, cat_lines, mixed_warning = summary(rows)
    ws2 = wb.create_sheet("Summary")
    header_row = 1
    if mixed_warning:
        ws2.append([mixed_warning])
        ws2["A1"].font = Font(bold=True, italic=True)
        ws2.append([])
        header_row = 3
    for currency in sorted(spend_by_currency):
        total_spend = spend_by_currency[currency]
        dead_spend = dead_spend_by_currency.get(currency, 0.0)
        label_suffix = f" ({currency})" if len(spend_by_currency) > 1 else ""
        ws2.append([f"Total spend{label_suffix}", round(total_spend, 2)])
        ws2.append([f"Dead-weight spend{label_suffix}", round(dead_spend, 2)])
        pct = round(100 * dead_spend / total_spend, 1) if total_spend else 0
        ws2.append([f"Dead-weight share of spend{label_suffix}", f"{pct}%"])
        header_row += 3
    ws2.append(["Dead-weight items (all currencies)", dead_count])
    header_row += 1
    ws2.append([])
    header_row += 1
    ws2.append(["Category", "Item count", "Avg cost per wear"])
    for cat, count, avg in cat_lines:
        ws2.append([cat, count, avg])
    for cell in ws2[header_row]:
        cell.font = Font(bold=True)
    for col in ws2.columns:
        width = max(len(str(c.value)) if c.value is not None else 0 for c in col) + 2
        ws2.column_dimensions[col[0].column_letter].width = min(width, 30)

    wb.save(out_path)
    print(f"Wrote {out_path}")


def write_csv_fallback(rows, out_path):
    csv_path = out_path.rsplit(".", 1)[0] + ".csv"
    headers = ["garment", "category", "price", "currency", "purchase_date",
               "wear_count", "months_owned", "cost_per_wear", "status", "notes"]
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        for r in rows:
            writer.writerow({h: r.get(h, "") for h in headers})
    print(f"openpyxl not installed -- wrote {csv_path} instead of an xlsx.")


def main():
    if len(sys.argv) != 3:
        print("Usage: python scripts/build-sheet.py <input.csv> <output.xlsx>")
        sys.exit(1)
    try:
        rows = load_rows(sys.argv[1])
    except RowError as exc:
        print(f"Bad input in {sys.argv[1]}: {exc}")
        sys.exit(1)
    if not rows:
        print("No garment rows found in input CSV.")
        sys.exit(1)
    write_xlsx(rows, sys.argv[2])


if __name__ == "__main__":
    main()
