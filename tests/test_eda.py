import pandas as pd
import numpy as np
import sys
import os

# Add parent directory to path to import utils
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.data_loader import get_column_types
from utils.eda_engine import get_basic_stats, get_missing_info, detect_outliers
from utils.insights import generate_summary

def test_eda_logic():
    print("Creating dummy dataset...")
    data = {
        'A': [1, 2, 3, 4, 100], # Numeric with outlier
        'B': ['x', 'y', 'x', 'y', 'z'], # Categorical
        'C': [1.1, 2.2, np.nan, 4.4, 5.5], # Numeric with missing
        'D': [1, 1, 1, 1, 1] # Constant (not explicitly handled but good to check)
    }
    df = pd.DataFrame(data)
    
    print("Testing get_column_types...")
    types = get_column_types(df)
    assert 'A' in types['numeric']
    assert 'B' in types['categorical']
    print("Passed.")
    
    print("Testing get_basic_stats...")
    stats = get_basic_stats(df)
    assert stats['rows'] == 5
    assert stats['columns'] == 4
    print("Passed.")
    
    print("Testing get_missing_info...")
    missing = get_missing_info(df)
    assert missing.loc['C', 'Missing Values'] == 1
    print("Passed.")
    
    print("Testing detect_outliers...")
    outliers = detect_outliers(df, types['numeric'])
    # A has 100, which should be an outlier
    # Q1=2, Q3=4, IQR=2. Upper = 4 + 3 = 7. 100 > 7.
    assert outliers['A'] == 1
    print("Passed.")
    
    print("Testing generate_summary...")
    summary = generate_summary(df, types, stats, missing, outliers)
    assert "5 rows" in summary
    assert "outliers detected" in summary.lower()
    print("Passed.")
    
    print("All tests passed!")

if __name__ == "__main__":
    test_eda_logic()
