import os
import pandas as pd
import matplotlib.pyplot as plt  
import seaborn as sns


# Exercise 1
df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

print(df.head())
print(df.groupby("region")["revenue"].sum().reset_index())

df["month"] = df["order_date"].dt.month
os.makedirs("charts", exist_ok=True)

print(df["month"])

print("Duplicate IDs:", df["order_id"].duplicated().sum())
print("Years in dataset:", df["order_date"].dt.year.dropna().unique().tolist()) # "count" counts non-blank values, so we can use it to count the number of orders per region

by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()

by_region["aov"] = by_region["revenue"] / by_region["order_id"] # calculating average order value

print(by_region.sort_values("aov", ascending=False))


# Exercise 2

by_region = (df.groupby("region")['revenue'].sum().reset_index()
             .sort_values('revenue', ascending=False))

print(by_region)

plt.figure(figsize=(10,5))
plt.bar(by_region['region'], by_region['revenue'], color="#f8b3de")
plt.title('Total Revenue by Region')
plt.xlabel("Region")
plt.ylabel('Revenue ($)')
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()

top = by_region.iloc[0]
print(f"Top region: {top['region']} is top reion with revenue of ${top['revenue']:.2f}")

monthly = df.groupby("month")["revenue"].sum().reset_index()
month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

plt.figure(figsize=(10,5))
plt.plot(monthly["month"], monthly["revenue"], marker="o", color="#f8b3de")
plt.xticks(monthly["month"], month_names)
plt.title("Total Revenue by Month")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_revenue_by_month.png", dpi=150)
plt.show()

peak = monthly.loc[monthly["revenue"].idxmax()]
average = monthly["revenue"].mean()
pct_above = (peak["revenue"] - average) / average * 100
print(f"Peak month: {month_names[int(peak['month'])-1]}, {pct_above:.1f}% above the monthly average.")

# Exercise 3

plt.figure(figsize=(10,5))
plt.hist(df["revenue"], bins=20, color="#f8b3de", edgecolor="black")
plt.title("Distribution of Order Sizes")
plt.xlabel("Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_size_distribution.png", dpi=150)
plt.show()

median = df["revenue"].median()
