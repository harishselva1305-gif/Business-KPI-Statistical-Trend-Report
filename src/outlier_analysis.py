def iqr_outliers(df, columns):
    result = {}
    for col in columns:
        q1 = df[col].quantile(.25)
        q3 = df[col].quantile(.75)
        iqr = q3 - q1
        lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        mask = (df[col] < lower) | (df[col] > upper)
        result[col] = {"q1": q1, "q3": q3, "iqr": iqr, "lower_bound": lower,
                       "upper_bound": upper, "outlier_count": int(mask.sum()), "outlier_rows": df[mask]}
    return result
