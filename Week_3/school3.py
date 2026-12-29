import pandas as pd
df = pd.read_csv('data.csv')
x = df[["Duration","Maxpulse"]]
print(x.head())