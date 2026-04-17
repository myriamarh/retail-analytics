import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "retail_sales_2025.csv"
DASHBOARD_DIR = ROOT / "dashboard"
DASHBOARD_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_PATH)
df["order_date"] = pd.to_datetime(df["order_date"])
df["order_datetime"] = pd.to_datetime(df["order_datetime"])

missing_values = df.isna().sum().sort_values(ascending=False)
duplicate_rows = df.duplicated().sum()
negative_prices = (df["unit_selling_price"] < 0).sum()
invalid_discount = ((df["discount_pct"] < 0) | (df["discount_pct"] > 100)).sum()

print("DATA QUALITY")
print("Missing values:\n", missing_values[missing_values > 0])
print("Duplicate rows:", duplicate_rows)
print("Negative prices:", negative_prices)
print("Invalid discounts:", invalid_discount)

kpis = {
    "total_net_revenue": df["net_revenue"].sum(),
    "total_net_margin": df["net_margin"].sum(),
    "orders": df["order_id"].nunique(),
    "items_sold": df["quantity"].sum(),
    "average_order_value": df.groupby("order_id")["net_revenue"].sum().mean(),
    "return_rate": df["returned"].mean(),
}
print("\nKPI SNAPSHOT")
for key, value in kpis.items():
    print(f"{key}: {value:,.2f}" if isinstance(value, float) else f"{key}: {value}")

monthly = (
    df.groupby("year_month", as_index=False)["net_revenue"]
      .sum()
      .rename(columns={"net_revenue": "monthly_net_revenue"})
)
monthly["year_month"] = pd.to_datetime(monthly["year_month"])
monthly = monthly.sort_values("year_month")

plt.figure(figsize=(10, 5))
plt.plot(monthly["year_month"], monthly["monthly_net_revenue"], marker="o")
plt.title("Monthly Net Revenue")
plt.xlabel("Month")
plt.ylabel("EUR")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(DASHBOARD_DIR / "monthly_net_revenue.png", dpi=160)
plt.close()

category_perf = df.groupby("category", as_index=False)["net_revenue"].sum().sort_values("net_revenue", ascending=False)
plt.figure(figsize=(9, 5))
plt.bar(category_perf["category"], category_perf["net_revenue"])
plt.title("Net Revenue by Category")
plt.xlabel("Category")
plt.ylabel("EUR")
plt.xticks(rotation=35, ha="right")
plt.tight_layout()
plt.savefig(DASHBOARD_DIR / "net_revenue_by_category.png", dpi=160)
plt.close()

discount_perf = (
    df.groupby("discount_pct", as_index=False)
      .agg(net_margin=("net_margin", "sum"), order_count=("order_id", "nunique"))
      .sort_values("discount_pct")
)
plt.figure(figsize=(9, 5))
plt.scatter(discount_perf["discount_pct"], discount_perf["net_margin"], s=discount_perf["order_count"] * 2)
plt.title("Discount Level vs Net Margin")
plt.xlabel("Discount %")
plt.ylabel("Net Margin (EUR)")
plt.tight_layout()
plt.savefig(DASHBOARD_DIR / "discount_vs_margin.png", dpi=160)
plt.close()

channel_perf = df.groupby("channel", as_index=False).agg(
    net_revenue=("net_revenue", "sum"),
    return_rate=("returned", "mean")
)
fig = px.bar(channel_perf, x="channel", y="net_revenue", hover_data=["return_rate"], title="Channel Revenue and Return Rate")
fig.write_html(DASHBOARD_DIR / "channel_performance_interactive.html", include_plotlyjs="cdn")

fig2 = px.line(monthly, x="year_month", y="monthly_net_revenue", title="Interactive Monthly Net Revenue")
fig2.write_html(DASHBOARD_DIR / "monthly_net_revenue_interactive.html", include_plotlyjs="cdn")
