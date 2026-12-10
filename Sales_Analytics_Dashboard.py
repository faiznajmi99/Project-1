
# ==================================================
# SALES PERFORMANCE ANALYSIS
# PROFESSIONAL DATA ANALYTICS DASHBOARD
# ==================================================

# STEP 1: IMPORT LIBRARIES

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.ticker as mtick

from pathlib import Path
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score


# STEP 2: LOAD DATASET

file_path = (
    Path(__file__).parent.parent
    / "sales_performance_malaysia_sample.csv"
)

df = pd.read_csv(file_path)

df["OrderDate"] = pd.to_datetime(df["OrderDate"])

print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)


# STEP 3: CALCULATE BUSINESS KPIs

total_revenue = df["Sales_RM"].sum()

total_profit = df["Profit_RM"].sum()

total_orders = df["OrderID"].nunique()

average_order_value = total_revenue / total_orders

print("\nBUSINESS PERFORMANCE")
print("Total Revenue: RM", round(total_revenue, 2))
print("Total Profit: RM", round(total_profit, 2))
print("Total Orders:", total_orders)
print("Average Order Value: RM", round(average_order_value, 2))


# STEP 4: MONTHLY SALES ANALYSIS

monthly_sales = (
    df.set_index("OrderDate")["Sales_RM"]
    .resample("MS")
    .sum()
    .reset_index()
)

monthly_sales.columns = ["Month", "TotalSales"]

monthly_sales["MonthNumber"] = range(len(monthly_sales))


# STEP 5: TRAIN LINEAR REGRESSION MODEL

X = monthly_sales[["MonthNumber"]]
y = monthly_sales["TotalSales"]

split_index = int(len(monthly_sales) * 0.75)

X_train = X.iloc[:split_index]
X_test = X.iloc[split_index:]

y_train = y.iloc[:split_index]
y_test = y.iloc[split_index:]

model = LinearRegression()

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\nFORECAST MODEL PERFORMANCE")
print("MAE: RM", round(mae, 2))
print("R-squared:", round(r2, 3))


# STEP 6: FORECAST NEXT 3 MONTHS

final_model = LinearRegression()

final_model.fit(X, y)

future_months = pd.DataFrame({
    "MonthNumber": [
        len(monthly_sales),
        len(monthly_sales) + 1,
        len(monthly_sales) + 2
    ]
})

future_months["ForecastSales"] = (
    final_model.predict(future_months[["MonthNumber"]])
)

last_date = monthly_sales["Month"].max()

future_months["Month"] = [
    last_date + pd.DateOffset(months=i)
    for i in [1, 2, 3]
]


# STEP 7: PREPARE REGIONAL SALES

region_sales = (
    df.groupby("Region")["Sales_RM"]
    .sum()
    .sort_values(ascending=False)
)


# STEP 8: PREPARE CATEGORY SALES

category_sales = (
    df.groupby("Category")["Sales_RM"]
    .sum()
    .sort_values(ascending=False)
)


# STEP 9: PREPARE CATEGORY PROFIT

category_profit = (
    df.groupby("Category")["Profit_RM"]
    .sum()
    .sort_values(ascending=False)
)


# STEP 10: PREPARE CORRELATION DATA

numeric_data = df[
    [
        "Quantity",
        "UnitPrice_RM",
        "UnitCost_RM",
        "Discount",
        "Sales_RM",
        "Profit_RM"
    ]
]

correlation_matrix = numeric_data.corr()


# ==================================================
# STEP 11: CREATE PROFESSIONAL DASHBOARD
# ==================================================

sns.set_theme(style="whitegrid")

fig, axes = plt.subplots(2, 3, figsize=(20, 12))

fig.suptitle(
    "SALES PERFORMANCE ANALYTICS DASHBOARD",
    fontsize=22,
    fontweight="bold",
    y=0.99
)


# KPI SUMMARY

fig.text(
    0.13, 0.92,
    f"TOTAL REVENUE\nRM {total_revenue:,.2f}",
    ha="center", fontsize=12, fontweight="bold"
)

fig.text(
    0.38, 0.92,
    f"TOTAL PROFIT\nRM {total_profit:,.2f}",
    ha="center", fontsize=12, fontweight="bold"
)

fig.text(
    0.63, 0.92,
    f"TOTAL ORDERS\n{total_orders:,}",
    ha="center", fontsize=12, fontweight="bold"
)

fig.text(
    0.88, 0.92,
    f"AVERAGE ORDER VALUE\nRM {average_order_value:,.2f}",
    ha="center", fontsize=12, fontweight="bold"
)


# GRAPH 1: MONTHLY SALES TREND

ax = axes[0, 0]

ax.plot(
    monthly_sales["Month"],
    monthly_sales["TotalSales"],
    marker="o",
    label="Actual Sales",
    linewidth=2
)

ax.plot(
    future_months["Month"],
    future_months["ForecastSales"],
    marker="s",
    linestyle="--",
    label="Forecast Sales",
    linewidth=2
)

ax.set_title("Monthly Sales Trend", fontweight="bold")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue (RM)")
ax.yaxis.set_major_formatter(
    mtick.StrMethodFormatter("RM {x:,.0f}")
)
ax.tick_params(axis="x", rotation=45)
ax.legend()


# GRAPH 2: ACTUAL VS PREDICTED SALES

ax = axes[0, 1]

ax.plot(
    monthly_sales["Month"].iloc[split_index:],
    y_test,
    marker="o",
    label="Actual Sales"
)

ax.plot(
    monthly_sales["Month"].iloc[split_index:],
    y_pred,
    marker="s",
    linestyle="--",
    label="Predicted Sales"
)

ax.set_title("Actual vs Predicted Sales", fontweight="bold")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue (RM)")
ax.yaxis.set_major_formatter(
    mtick.StrMethodFormatter("RM {x:,.0f}")
)
ax.tick_params(axis="x", rotation=45)
ax.legend()


# GRAPH 3: SALES BY REGION

ax = axes[0, 2]

region_sales.plot(
    kind="bar",
    ax=ax
)

ax.set_title("Sales by Region", fontweight="bold")
ax.set_xlabel("Region")
ax.set_ylabel("Revenue (RM)")
ax.yaxis.set_major_formatter(
    mtick.StrMethodFormatter("RM {x:,.0f}")
)
ax.tick_params(axis="x", rotation=30)


# GRAPH 4: SALES BY CATEGORY

ax = axes[1, 0]

category_sales.plot(
    kind="bar",
    ax=ax
)

ax.set_title("Sales by Product Category", fontweight="bold")
ax.set_xlabel("Category")
ax.set_ylabel("Revenue (RM)")
ax.yaxis.set_major_formatter(
    mtick.StrMethodFormatter("RM {x:,.0f}")
)
ax.tick_params(axis="x", rotation=30)


# GRAPH 5: PROFIT BY CATEGORY

ax = axes[1, 1]

category_profit.plot(
    kind="bar",
    ax=ax
)

ax.set_title("Profit by Product Category", fontweight="bold")
ax.set_xlabel("Category")
ax.set_ylabel("Profit (RM)")
ax.yaxis.set_major_formatter(
    mtick.StrMethodFormatter("RM {x:,.0f}")
)
ax.tick_params(axis="x", rotation=30)


# GRAPH 6: CORRELATION HEATMAP

ax = axes[1, 2]

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5,
    ax=ax
)

ax.set_title("Sales Correlation Heatmap", fontweight="bold")


# FINAL DASHBOARD FORMATTING

plt.tight_layout(rect=[0, 0, 1, 0.88])

# Save dashboard as an image

output_path = (
    Path(__file__).parent / "sales_dashboard.png"
)

plt.savefig(
    output_path,
    dpi=300,
    bbox_inches="tight"
)

print("\nDashboard saved successfully!")
print("Location:", output_path)

plt.show()
