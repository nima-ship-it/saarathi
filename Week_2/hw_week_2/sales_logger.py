""" Q2. Sales logger (files)
Build a small program, sales_logger.py, that:
1.	Creates sales_log.txt (in write mode) with a header line date,item,amount.
2.	Appends at least five sales lines. At least two items must have Nepali names (for example
मोमो, चिया).
3.	Reads the file back and, using comprehensions, prints:
–	the number of sales,
–	the total amount,
–	the top 3 sales using sorted(key=lambda ...).
4.	Can be re-run safely: running it twice must not create duplicate headers or crash.
Rules: Use with open(...) and encoding="utf-8" everywhere.
Answer in comments: What would have happened to your data if you had used "w" instead of
"a" in Step 2? Which mode would you use for raw data you must never lose? """

# File location
from pathlib import Path

# STEP 1: Create the file with a header only if it doesn't exist.
FILE = Path("sales_log.txt")

if not FILE.exists():
    with open(FILE, "w", encoding="utf-8") as f:
        f.write("date,item,amount\n")

# Step 2: Append at least five sales records.

sales = [
    "2026-12-21,मोमो,180\n",
    "2026-12-21,चिया,30\n",
    "2026-12-21,Tea,50\n",
    "2026-12-21,Coffee,120\n",
    "2026-12-21,Momo,200\n"    
]

with open(FILE,"a", encoding="utf-8") as f:
          f.writelines(sales)

# STEP 3: Read the file.
with open(FILE,"r", encoding="utf-8") as f:
      lines = f.readlines()

# Remove header and empty lines.
records = [
      line.strip().split(",")
      for line in lines[1:]
      if line.strip()]

# Convert record in to dictionaries.
sales_data = [
      {
            "date": row[0],
            "item": row[1],
            "amount": float(row[2])
      }
      for row in records
]

# STEP 4: Calculate statisticcs using comprehensions.
number_of_sales = len(sales_data)

total_amount = sum(
      [sale["amount"] for sale in sales_data]
      )

top_3_sales = sorted(
      sales_data,
      key=lambda sale: sale["amount"],
      reverse=True
)[:3]

# STEP 5: Print results.
print("Total number of sales: ", number_of_sales)
print("Total sales amount Rs. ", total_amount)

print("\nTop 3 sales:")

for sale in top_3_sales:
      print(sale["item"], "Rs.", sale["amount"])

# ANSWER IN COMMENTS:
""" If we used"w instead of "a" a in step 2, the prevoius
data would be erased and replaced."""

"""For raw data that mus never be lost, use"a" (append mode) to preserve existing record."""



