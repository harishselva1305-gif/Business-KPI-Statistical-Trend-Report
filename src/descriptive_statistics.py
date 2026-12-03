import pandas as pd

def summary_statistics(df, columns=None):
    columns = columns or ["sales", "profit", "orders", "customers", "marketing_spend", "profit_margin_pct"]
    summary = df[columns].describe(percentiles=[.25, .5, .75]).T
    summary["variance"] = df[columns].var()
    summary["mode"] = df[columns].mode().iloc[0] if not df[columns].mode().empty else None
    return summary
