#1: A stranger could state the key findings of each chart in about 10 seconds becasue every chart has a title, labels, and sorted bars.
#3: This all kind of was difficult and unclear. I had a lot of help from my friend Tyler because I wasn't able to really follow what was happening in class today and Claude basically told me to rewrite everything I already had. Tyler already took this class and he said he'd help explain the capstone to me but I'm kinda lost. I just need an 82% on it so hopefully it starts to comes to me.
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

os.makedirs("charts", exist_ok=True)

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

if "revenue" not in df.columns:
    df["revenue"] = df["unit_price"] * df["quantity_sold"]

print(df.head())

print("--- Exercise 1 ---")

by_region = df.groupby("region")["revenue"].sum().reset_index()
by_region = by_region.sort_values("revenue", ascending=False)

plt.figure(figsize=(8, 5))
plt.bar(by_region["region"], by_region["revenue"], color="#fbbf24")
plt.title("Total Revenue by Region", fontsize=14, fontweight="bold")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()

top_region = by_region.iloc[0]["region"]
top_revenue = by_region.iloc[0]["revenue"]
print(f"Q1: Top region is {top_region} with ${top_revenue:,.0f} in revenue.")

print("--- Exercise 2 ---")

monthly = df.groupby("month")["revenue"].sum().reset_index()

plt.figure(figsize=(10, 5))
plt.plot(monthly["month"], monthly["revenue"],
         marker="o", color="#60a5fa", linewidth=2)
plt.title("Monthly Revenue Trend", fontsize=14, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.show()

peak = monthly.loc[monthly["revenue"].idxmax()]
avg_month = monthly["revenue"].mean()
pct_above = (peak["revenue"] - avg_month) / avg_month * 100
print(f"Q2: Peak month is {int(peak['month'])} with ${peak['revenue']:,.0f}, "
      f"{pct_above:.1f}% above the monthly average of ${avg_month:,.0f}.")

print("--- Exercise 3 ---")

plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="#34d399", edgecolor="black", alpha=0.8)
plt.title("Order Size Distribution", fontsize=14, fontweight="bold")
plt.xlabel("Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.show()

median_order = df["revenue"].median()
mean_order = df["revenue"].mean()
print(f"Q3: Median order: ${median_order:,.2f}")
print(f"Q3: Mean order:   ${mean_order:,.2f}")

if mean_order > median_order * 1.05:
    skew = "right-skewed"
elif mean_order < median_order * 0.95:
    skew = "left-skewed"
else:
    skew = "approximately symmetric"
print(f"Q3: The distribution looks {skew}.")
# The distribution is right-skewed, so a few very large orders pull the mean above the median. An analyst should report the median as the typical order.

print("--- Exercise 4 ---")

# Q4: Which day of the week drives the most revenue?
# Chart choice: bar chart, because days of the week are discrete categories, and I fixed the order Monday to Sunday so it reads naturally.
# A line chart would imply a continuous trend, and a pie chart is bad with more than 4 slices.
df["weekday"] = df["order_date"].dt.day_name()

day_order = ["Monday", "Tuesday", "Wednesday", "Thursday",
             "Friday", "Saturday", "Sunday"]

by_day = df.groupby("weekday")["revenue"].sum().reindex(day_order).reset_index()

plt.figure(figsize=(9, 5))
plt.bar(by_day["weekday"], by_day["revenue"], color="#f472b6")
plt.title("Total Revenue by Day of Week", fontsize=14, fontweight="bold")
plt.xlabel("Day of Week")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.show()

best_day = by_day.loc[by_day["revenue"].idxmax()]
share = best_day["revenue"] / by_day["revenue"].sum() * 100
print(f"Q4: {best_day['weekday']} leads with ${best_day['revenue']:,.0f}, "
      f"{share:.1f}% of total revenue.")

print("--- Exercise 5 ---")

sns.set_theme(style="darkgrid")

plt.figure(figsize=(8, 5))
sns.barplot(data=by_region, x="region", y="revenue", color="#fbbf24")
plt.title("Total Revenue by Region (Seaborn)", fontsize=14, fontweight="bold")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q5_seaborn_region.png", dpi=150)
plt.show()

# Difference: seaborn takes the whole DataFrame plus column names as strings, so there is no need to pass two separate arrays. The darkgrid theme also looks more polished by default.

print("--- Exercise 6 ---")

summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count"),
).reset_index()
summary["avg_order_value"] = summary["total_revenue"] / summary["order_count"]

print(summary)

most_orders = summary.loc[summary["order_count"].idxmax(), "region"]
highest_aov = summary.loc[summary["avg_order_value"].idxmax(), "region"]
print(f"Q6: Most orders: {most_orders}. Highest average order value: {highest_aov}.")


