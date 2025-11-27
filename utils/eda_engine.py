import pandas as pd
import numpy as np

def get_basic_stats(df):
    """Returns basic statistics of the dataframe."""
    return {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "duplicates": df.duplicated().sum(),
        "memory_usage": df.memory_usage(deep=True).sum() / 1024 ** 2  # In MB
    }

def get_missing_info(df):
    """Returns missing value statistics."""
    missing = df.isnull().sum()
    missing_percent = (missing / len(df)) * 100
    return pd.DataFrame({'Missing Values': missing, 'Percentage': missing_percent}).sort_values(by='Percentage', ascending=False)

def detect_outliers(df, numeric_cols):
    """Detects outliers using IQR method."""
    outliers = {}
    for col in numeric_cols:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        count = ((df[col] < lower_bound) | (df[col] > upper_bound)).sum()
        outliers[col] = count
    return outliers
