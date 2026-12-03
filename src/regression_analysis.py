from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_squared_error
import pandas as pd

def fit_sales_regression(df):
    features = ["orders", "customers", "marketing_spend", "discount_rate"]
    X = df[features].fillna(0)
    y = df["sales"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.25, random_state=42)
    model = LinearRegression()
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    metrics = {"r2": r2_score(y_test, predictions), "rmse": mean_squared_error(y_test, predictions)**0.5}
    coefficients = pd.Series(model.coef_, index=features).sort_values(ascending=False)
    return model, metrics, coefficients
