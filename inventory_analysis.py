import pandas as pd

df = pd.read_csv("data/inventory.csv")
waste_rate = df["waste_units"].sum() / df["total_units"].sum()
print(f"Waste Rate: {waste_rate:.2%}")

stockouts = df[df["stockout"] == True]
print(f"Stockouts: {len(stockouts)} SKUs")
