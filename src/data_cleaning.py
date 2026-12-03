import pandas as pd

def clean_data(df):
    df = df.copy()
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    numeric = ["customers", "orders", "sales", "costs", "discount_rate", "marketing_spend", "profit"]
    for col in numeric:
        df[col] = pd.to_numeric(df[col], errors="coerce")
        df[col] = df[col].fillna(df[col].median())
    df = df.dropna(subset=["transaction_id", "date"])
    df = df.drop_duplicates(subset=["transaction_id"])
    df = df[df["sales"] >= 0]
    df["month"] = df["date"].dt.to_period("M").astype(str)
    df["profit_margin_pct"] = (df["profit"] / df["sales"].replace(0, pd.NA) * 100).fillna(0)
    return df
