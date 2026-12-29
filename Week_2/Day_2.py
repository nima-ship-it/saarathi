
CSV files examination..


import csv
with open("customers.csv", newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    header = next(reader)
    rows = list(reader)

print(header)
print(rows[0])
print(rows[2])

import csv
from pathlib import Path
summary = [
        {"branch": "Baneshwor", "total": 12500, "rows": 3},
        {"branch": "Lalitpur", "total": 8100, "rows": 2},
]

out = Path("reports") / "branch_summary.csv)"
out.parent.mkdir(parents=True, exist_ok=True)
with open(out, "w", newline="", encoding="utf-8") as f:
        w =csv.DictWriter(f, fieldnames=["branch", "total", "rows"])
        w.writeheader()
        w.writerows(summary)

