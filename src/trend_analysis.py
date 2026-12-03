import pandas as pd

def monthly_trend(df):
    monthly = df.groupby(df["date"].dt.to_period("M")).agg(
        sales=("sales", "sum"), profit=("profit", "sum"), orders=("orders", "sum")
    ).reset_index()
    monthly["date"] = monthly["date"].astype(str)
    monthly["sales_change_pct"] = monthly["sales"].pct_change() * 100
    return monthly
