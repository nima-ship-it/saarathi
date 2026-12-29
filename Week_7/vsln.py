import os
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib.pyplot as plt
import seaborn as sn
import plotly.express as px

rng = np.random.default_rng(7)
df = pd.DataFrame({
    "branch": rng.choice(["Baneshwor","Laltipur","Bhaktrapur"], 60, p=[.5,.3,.2]),
    "month": np.repeat(["Apr", "May", "Jun", "Jul", "Aug", "Sep"], 10),
    "items": rng.integers(1, 8, 60),
    "payment": rng.choice(["Cash", "eSewa","Khalti"],60)
})
df["amount"] = df["items"]*150 + rng.integers(0, 80, 60).round()
df["minutes"] = 8 + df["items"]*2 + rng.integers(-3, 4, 60)
by_branch = df.groupby("branch")["amount"].sum().sort_values()
by_month = df.groupby("month", sort=False)["amount"].sum()


plt.barh(by_branch.index, by_branch.values)
plt.title("Quick check: sales by branch (Rs)")
plt.show()
print(df.head(33).to_string(index=False))