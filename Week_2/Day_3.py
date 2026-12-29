# # from pathlib import Path
# # ROOT = Pathh.cwd().parent
# # DATA = ROOT / "data"
# # print(ROOT)



# VAT = 0.13
# # total = 0

# def with_vat(price):
#     total = 0
#     total = price * (1 * VAT)
#     return total

# print(round(with_vat(100), 2))
# print(total)
# print(VAT)



import sys
def main():
    path = sys.argv[1] if len(sys.argv)> 1 else "data/sales.csv"
    try:
        good, bad = clean_rows(load_rows(path))
    except (FileNotFoundError, KeyError, ValueError) as e:
        print(f"Cannot analyse: {e}")
        sys.exit(1)
    s = summarise(good)
    print(f"Rows used{s['rows']} . skipped {len(bad)} {bad}")
    print(f"Total Rs {s['total']:,.0f} . average Rs {s['average']:,.2f}")
    for name, amt in top_n(good, "branch"):
        print(f" {name:<10} Rs {amut:>9,.0f}")
    write_summary(s, "reports/summary.csv")

if __name__ == "__main__":
    main()