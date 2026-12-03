import os
import pandas as pd
import matplotlib.pyplot as plt

from src.data_cleaning import clean_data
from src.descriptive_statistics import summary_statistics
from src.outlier_analysis import iqr_outliers
from src.correlation_analysis import correlation_table
from src.regression_analysis import fit_sales_regression
from src.trend_analysis import monthly_trend

BASE = os.path.dirname(__file__)
RAW = os.path.join(BASE, "data", "raw", "business_kpi_data.csv")
OUT = os.path.join(BASE, "data", "processed")
CHARTS = os.path.join(BASE, "reports", "charts")
os.makedirs(OUT, exist_ok=True)
os.makedirs(CHARTS, exist_ok=True)

df = pd.read_csv(RAW)
clean = clean_data(df)
clean.to_csv(os.path.join(OUT, "cleaned_business_kpi_data.csv"), index=False)

stats = summary_statistics(clean)
stats.to_csv(os.path.join(OUT, "summary_statistics.csv"))
print("\\n=== Summary statistics ===\\n", stats.round(2))

outliers = iqr_outliers(clean, ["sales", "profit", "marketing_spend"])
for metric, details in outliers.items():
    print(f"{metric}: {details['outlier_count']} IQR outliers (bounds {details['lower_bound']:.2f}, {details['upper_bound']:.2f})")

corr = correlation_table(clean)
corr.to_csv(os.path.join(OUT, "correlation_matrix.csv"))
print("\\n=== Correlation matrix ===\\n", corr.round(2))

model, metrics, coefficients = fit_sales_regression(clean)
print("\\n=== Regression metrics ===\\n", metrics)
print(coefficients.round(2))

monthly = monthly_trend(clean)
monthly.to_csv(os.path.join(OUT, "monthly_trend.csv"), index=False)

plt.figure(figsize=(10,5))
plt.hist(clean["sales"], bins=25)
plt.title("Sales distribution")
plt.xlabel("Sales"); plt.ylabel("Transactions"); plt.tight_layout()
plt.savefig(os.path.join(CHARTS, "sales_distribution.png")); plt.close()

plt.figure(figsize=(10,5))
plt.scatter(clean["marketing_spend"], clean["sales"], alpha=.6)
plt.title("Marketing spend vs sales (association only)")
plt.xlabel("Marketing spend"); plt.ylabel("Sales"); plt.tight_layout()
plt.savefig(os.path.join(CHARTS, "marketing_sales_scatter.png")); plt.close()

plt.figure(figsize=(10,5))
plt.plot(monthly["date"], monthly["sales"], marker="o")
plt.title("Monthly sales trend")
plt.xlabel("Month"); plt.ylabel("Sales"); plt.xticks(rotation=45); plt.tight_layout()
plt.savefig(os.path.join(CHARTS, "monthly_sales_trend.png")); plt.close()

print("\\nAnalysis completed. Outputs are in data/processed and reports/charts.")
