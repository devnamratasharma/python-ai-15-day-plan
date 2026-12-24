import matplotlib

matplotlib.use("Agg")  # save charts to files, no window needed

import matplotlib.pyplot as plt
import pandas as pd

# 1. Load + check
df = pd.read_csv("days/day13/tickets.csv")
print("Rows before:", len(df))
print("\nEmpty cells per column:")
print(df.isna().sum())

# 2. Clean
df = df.drop_duplicates()                                       # remove duplicate rows
df["category"] = df["category"].str.strip().str.lower()         # trim + lowercase
df["priority"] = df["priority"].str.lower().fillna("unknown")   # empty → "unknown"
df["response_hours"] = df["response_hours"].fillna(df["response_hours"].mean().round(1))  # empty → average
print("\nRows after:", len(df))

# 3. Three insights
print("\n1) Tickets per category:")
print(df["category"].value_counts())
print("\n2) Average response hours per category:")
print(df.groupby("category")["response_hours"].mean().round(1))
print("\n3) Unresolved tickets:", len(df[df["resolved"] == "no"]))

# 4. Two charts
df["category"].value_counts().plot(kind="bar", title="Tickets per category")
plt.ylabel("Tickets")
plt.tight_layout()
plt.savefig("days/day13/tickets_per_category.png")
plt.close()

df["response_hours"].hist(bins=10)
plt.title("Response time (hours)")
plt.xlabel("Hours")
plt.ylabel("Tickets")
plt.tight_layout()
plt.savefig("days/day13/response_hours.png")
plt.close()

# 5. Save cleaned data
df.to_csv("days/day13/tickets_clean.csv", index=False)
print("\nSaved cleaned CSV + 2 charts")
