import pandas as pd
raw = pd.read_csv("messy_orders.csv")
df = raw.copy()

# 1. Load the file and show its shape, column types and first five rows.

print(df.shape)
print(df.columns)
print(df.dtypes)
print(df.tail())

# 2. List at least eight data quality problems you can see.
"""
a. Customers name are not in correct "Title" form.
b. Emails are not in correct email form, all email should in small letters.
c. Few of the data are missing and 1 row is completely empty.
d. Staus column is not properly written singular form.
e. Quantity few in text form rather than numberical value.
"""

# 1 Rename columns to snake_case and resolve the repeated price column

col_rename = df.rename(columns={"Unite Price": "snake_case"})

# 2 Remove the blank row, the TOTAL footer and exact duplicates

df = df.dropna(how="all")
df = df.drop_duplicates()
df = df.reset_index(drop=True)

# 3 Trim spaces and fix capitalisation in names, emails, cities and statuses
df["Customer Name"] = df["Customer Name"].str.strip().str.title()
df["EMAIL"] = df["EMAIL"].str.strip().str.lower()
df["City"] = df["City"].str.strip().str.title()
df["Status"] = df["Status"].str.strip().str.title()

# 4 Unify spelling variants in city, product and status
df["City"] = df["City"].str.strip().str.title().str.replace({"Ktm": "Kathmandu"})
df["Status"] = df["Status"].str.strip().str.title().str.replace({"Deliverd": "Delivered", "Shiped": "Shipped"})
df["Product"] = df["Product"].str.strip().str.title()
df["EMAIL"] = df["EMAIL"].str.strip().str.replace({"[at]": "@", "@@": "@","hari@example": "hari@example.com" })

# 5. Convert quantity and price to numeric types
# Clean quantity values, including text numbers and invalid negative values
df["Qty"] = (df["Qty"].astype("string").str.strip().str.lower().replace
             ({"one": 1, "two": 2, "-3": "0"})
)
df["Qty"] = pd.to_numeric(df["Qty"], errors="coerce")

# Clean and convert Unit Price
df["Unit Price"] = (
    df["Unit Price"].astype("string")
    .str.strip()
    .str.replace(r"(?i)^rs\.?\s*", "", regex=True)
    .str.replace(",", "", regex=False)
)
df["Unit Price"] = pd.to_numeric(df["Unit Price"], errors="coerce")


# 6. Convert dates to YYYY-MM-DD, reading ambiguous dates as day first
dt = pd.to_datetime(df["order_date"].str.strip(), format="mixed", dayfirst=True, errors="coerce")
df["order_date"] = dt.dt.strftime("%Y-%m-%d")


# 7. Add an issues column that explains each suspicious record
df["Issue"] = ""

# 1. What is the total revenue?
df["Total"] = df["Qty"] * df["Unit Price"]

# 2. Which product earns the most revenue, and which sells the most units?
most_revenue = df["Total"].max()
most_units = df["Qty"].max()


# 3. What is the revenue for each city?
city_revenue = df.groupby("City")["Total"].sum()

# 4. What share of orders is in each status? Use all cleaned rows for this question.
status_share = df["Status"].value_counts(normalize=True) * 100
print(status_share)

# 2. The cleaned file, clean_orders.csv
df.to_csv("clean_orders.csv", index=False, encoding="utf-8")

