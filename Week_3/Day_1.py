# # import pandas as pd
# # # print(pd.__version__)


# # prices = pd.Series([30, 150, 180],
# #                     index=["tea", "vegg momo", "chicken momo"])
# # print(prices)
# # print(prices["vegg momo"])


# import pandas as pd

# df = pd.DataFrame({  # dict keys become column names
#     # item names
#     "item":  ["tea", "veg momo", "chicken momo", "chowmein"],
#     "price": [30, 150, 180, 140],  # unit price in Rs
#     "sold":  [120, 45, 60, 38],  # units sold
# })  # close the dict
# # element-wise, row by row
# df["revenue"] = df["price"] * df["sold"]
# print(df)




# import pandas as pd


# # parse the CSV into a DataFrame
# orders = pd.read_csv("data/orders.csv")
# # print(orders.head())  # first 5 rows only




# # print (orders.shape)
# # print(list(orders.columns))
# # print(orders.dtypes)

# orders.info()
# # print(orders[["qty", "price"]].describe().round(1))




# # default: comma separator, UTF-8
# bad = pd.read_csv("data/customers_export.csv")
# # wrong: one column, BOM in its name
# print(bad.shape, list(bad.columns)[0][:30])


# # fields separated by ;
# cust = pd.read_csv("data/customers_export.csv", sep=";",
#                    # utf-8-sig strips the BOM; phone stays text
#                    encoding="utf-8-sig", dtype={"phone": str})
# print(cust)


# # no dtype: pandas guesses numbers
# wrong = pd.read_csv("data/customers_export.csv", sep=";",
#                     encoding="utf-8-sig")
# print(wrong["phone"].tolist())  # leading zeros lost
# print(cust["phone"].tolist())  # read as str: zeros kept


# # convert text to datetime while reading
# orders = pd.read_csv("data/orders.csv", parse_dates=["date"])
# print(orders["date"].dtype)  # a datetime64 type
# # .dt unlocks date parts
# print(orders["date"].dt.day_name().head(3).tolist())


# # pick one worksheet by name
# shrawan = pd.read_excel("data/sales_2083.xlsx", sheet_name="Shrawan",
#                         # skip the title row above the header
#                         skiprows=1)
# print(shrawan)


# import pandas as pd

# sheets = pd.read_excel("data/sales_2083.xlsx", sheet_name=None,
#                        skiprows=1)
# print(list(sheets))
# both = pd.concat(sheets, names=["month", "row"]).reset_index("month")
# print(both)

#if index=False: no extra row-numer column

# orders = pd.read_csv("data/orders.csv")
# orders.to_csv("reports/orders_clean.csv", index=False)
# #Excel needs openpyxl installed
# orders.to_excel("reports/orders.xlsx", index=False,
#                 sheet_name="order")




