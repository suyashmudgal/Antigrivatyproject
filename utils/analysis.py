import pandas as pd
import numpy as np
from scipy import stats

def get_basic_stats(df):
    """
    Returns basic statistics of the dataframe.
    """
    memory_usage = df.memory_usage(deep=True).sum() / (1024 * 1024) # MB
    return {
        'rows': df.shape[0],
        'columns': df.shape[1],
        'duplicates': df.duplicated().sum(),
        'memory_usage': memory_usage
    }

def get_missing_info(df):
    """
    Returns a dataframe with missing value information.
    """
    missing = df.isnull().sum()
    missing_percent = (missing / len(df)) * 100
    missing_df = pd.DataFrame({
        'Missing Values': missing,
        'Percentage': missing_percent
    })
    return missing_df.sort_values(by='Percentage', ascending=False)

def detect_outliers(df, numeric_cols):
    """
    Detects outliers using IQR method.
    """
    outlier_counts = {}
    for col in numeric_cols:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        
        outliers = df[(df[col] < lower_bound) | (df[col] > upper_bound)]
        outlier_counts[col] = len(outliers)
    
    return outlier_counts

def get_correlation_matrix(df, numeric_cols):
    """
    Returns the correlation matrix for numeric columns.
    """
    return df[numeric_cols].corr()
