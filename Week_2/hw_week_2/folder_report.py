"""Q3. Folder report with pathlib and csv
Create a folder data/ with at least three CSV files (for example jan.csv, feb.csv, mar.csv) with the columns
item,qty,price. Put at least one value containing a comma in a field (for example "Momo, Steam").
Write folder_report.py that:
1.	Builds all paths using pathlib from the project root (Path(__file__).resolve().parent), with no hard-coded
absolute paths.
2.	Uses .glob("*.csv") to find every file.
3.	Reads each file with csv.DictReader (remember newline="" and encoding="utf-8").
4.	Converts qty and price to numbers safely and calculates each file's total revenue (qty * price).
5.	Creates a reports/ folder (using mkdir(parents=True, exist_ok=True)) and writes reports/summary.csv
with DictWriter, with one row per file: file,rows,total_revenue.
Explain: Why is row.split(",") the wrong way to read these files? Show the exact line from your data that
would break it.
"""

import csv
from pathlib import Path


# 1. Find project root
ROOT =  Path(__file__).resolve().parent

# 2. Define data folder
DATA = ROOT / "data"

# 3. Find all CSV files
csv_files = DATA.glob("*.csv")

# 4. Store report information
report = []

for file_path in csv_files:

    total_revenue = 0
    rows = 0

    #5. Read each CSV file
    with open(file_path, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:

            try:
                qty = int(row["qty"])
                price = float(row["price"])

                total_revenue += qty * price
                rows += 1

            except (ValueError, TypeError):
                print("Invalid data:", row)

    # 6. Save each file's summary
    report.append({
        "file": file_path.name,
        "rows": rows,
        "total_revenue": total_revenue
    })


# 7. Create reports folder
REPORTS = ROOT / "reports"
REPORTS.mkdir(parents=True, exist_ok=True)

# 8. Write summary CSV
summary_file = REPORTS / "summary.csv"

with open(summary_file, "w", newline="", encoding="utf-8") as file:

    fieldnames = ["file", "rows", "total_revenue"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(report)

print("Folder report generated sucessfully!")

for item in report:
    print(item)

    