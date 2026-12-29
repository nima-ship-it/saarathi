# import pandas as pd
# # print(pd.__version__)


# prices = pd.Series([30, 150, 180],
#                     index=["tea", "vegg momo", "chicken momo"])
# print(prices)
# print(prices["vegg momo"])


import pandas as pd

df = pd.DataFrame({  # dict keys become column names
    # item names
    "item":  ["tea", "veg momo", "chicken momo", "chowmein"],
    "price": [30, 150, 180, 140],  # unit price in Rs
    "sold":  [120, 45, 60, 38],  # units sold
})  # close the dict
# element-wise, row by row
df["revenue"] = df["price"] * df["sold"]
print(df)