# Business KPI & Statistical Trend Report

## Project goal
Analyze business performance KPIs using descriptive and inferential statistics, group comparisons, outlier detection, correlation, basic regression, and time trends.

## Dataset
`data/raw/business_kpi_data.csv` is a synthetic practice dataset with 300 transaction-level records. It includes transaction/date, region, sales channel, product category, customers, orders, sales, costs, discount rate, marketing spend, and profit. A few missing values and unusual values were intentionally inserted to practice data quality/outlier handling.

## Setup
1. Install Python 3.10+.
2. Open terminal in the project folder.
3. Run `python -m venv .venv`
4. Activate: Windows `\.venv\\Scripts\\activate`; macOS/Linux `source .venv/bin/activate`
5. Install: `pip install -r requirements.txt`
6. Run the pipeline: `python main.py`
7. Or open `notebooks/Business_KPI_Statistical_Analysis.ipynb` and run all cells.

## Outputs
- cleaned CSV
- summary-statistics CSV
- correlation matrix CSV
- monthly trend CSV
- charts in `reports/charts/`

## Methods
- Summary stats: mean, median, mode, quartiles, standard deviation, variance, range
- Outliers: IQR rule (1.5 × IQR)
- Group comparisons: region, channel, category
- Correlation: Pearson correlation
- Regression: train/test split and linear regression, R² and RMSE
- Trend: monthly sales, profit, orders, percentage change

## Assumptions and caveats
- Synthetic data only; no conclusions apply to a real business.
- Median imputation is a simple choice for missing numeric values; review before production use.
- Outliers are flagged, not automatically removed.
- Correlation does not prove causation.
- Regression is exploratory and not causal.
