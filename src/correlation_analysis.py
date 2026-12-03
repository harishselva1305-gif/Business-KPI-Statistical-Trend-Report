def correlation_table(df, columns=None):
    columns = columns or ["sales", "profit", "orders", "customers", "marketing_spend", "discount_rate"]
    return df[columns].corr(method="pearson")
