
# ==========================================
# PEARSON CORRELATION + REGRESSION GRAPH
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path
from scipy.stats import pearsonr
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score


# STEP 1: Load dataset

file_path = (
    Path(__file__).parent.parent
    / "sales_performance_malaysia_sample.csv"
)

df = pd.read_csv(file_path)


# STEP 2: Select variables

# X = Quantity
# Y = Sales

X = df[["Quantity"]]
y = df["Sales_RM"]


# STEP 3: Calculate Pearson correlation

r, p_value = pearsonr(df["Quantity"], y)

print("Pearson correlation:", round(r, 4))
print("P-value:", round(p_value, 4))


# STEP 4: Train Linear Regression

model = LinearRegression()

model.fit(X, y)

predictions = model.predict(X)

r_squared = r2_score(y, predictions)


# STEP 5: Create beautiful graph

sns.set_theme(style="whitegrid", context="notebook")

plt.figure(figsize=(11, 7))

sns.regplot(
    x=df["Quantity"],
    y=df["Sales_RM"],
    ci=95,
    scatter_kws={
        "alpha": 0.65,
        "s": 55
    },
    line_kws={
        "linewidth": 2.5
    }
)


# STEP 6: Add title and labels

plt.title(
    "Relationship Between Quantity and Sales",
    fontsize=17,
    fontweight="bold",
    pad=20
)

plt.xlabel("Quantity Sold", fontsize=12)
plt.ylabel("Sales (RM)", fontsize=12)


# STEP 7: Add Pearson correlation information

equation = (
    f"Sales = {model.intercept_:.2f} "
    f"+ {model.coef_[0]:.2f} × Quantity"
)

information = (
    f"Pearson r = {r:.3f}\n"
    f"R² = {r_squared:.3f}\n"
    f"P-value = {p_value:.4g}\n"
    f"{equation}"
)

plt.text(
    0.05,
    0.95,
    information,
    transform=plt.gca().transAxes,
    fontsize=10,
    verticalalignment="top",
    bbox=dict(
        boxstyle="round,pad=0.6",
        facecolor="white",
        alpha=0.9
    )
)


# STEP 8: Final presentation

plt.tight_layout()

plt.savefig(
    "pearson_correlation.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()




print("P-value:", repr(p_value))
print(f"P-value (scientific notation): {p_value:.15e}")

print("\nPEARSON CORRELATION ANALYSIS")
print("----------------------------")

print(f"Pearson correlation: {r:.3f}")
print(f"P-value: {p_value:.10e}")

if r > 0:
    print("Relationship: Positive")
elif r < 0:
    print("Relationship: Negative")
else:
    print("Relationship: No linear correlation")

if p_value < 0.05:
    print("Statistical significance: Significant")
else:
    print("Statistical significance: Not significant")