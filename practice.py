import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------
# Expense Data (Real-life style)
# ---------------------------
data = {
    "Date": ["2026-01-01", "2026-01-02", "2026-01-03", "2026-01-04", "2026-01-05"],
    "Category": ["Food", "Transport", "Food", "Shopping", "Bills"],
    "Amount": [200, 50, 150, 500, 300]
}

df = pd.DataFrame(data)

# ---------------------------
# Analysis
# ---------------------------

total_spent = df["Amount"].sum()
avg_spent = df["Amount"].mean()
max_spent = df["Amount"].max()
min_spent = df["Amount"].min()

print("===== EXPENSE REPORT =====")
print(df)
print("\nTotal Spent:", total_spent)
print("Average Spend:", avg_spent)
print("Max Spend:", max_spent)
print("Min Spend:", min_spent)

# Category-wise spending
category_sum = df.groupby("Category")["Amount"].sum()
print("\nCategory Wise Spending:\n", category_sum)

# ---------------------------
# Visualization
# ---------------------------

plt.figure(figsize=(6,4))
plt.bar(df["Category"], df["Amount"], color="green")
plt.title("Expense Breakdown")
plt.xlabel("Category")
plt.ylabel("Amount")
plt.show()