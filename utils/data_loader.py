import streamlit as st
import pandas as pd
import numpy as np

@st.cache_data
def load_data(file):
    """
    Loads a CSV file into a Pandas DataFrame.
    """
    try:
        df = pd.read_csv(file)
        # Basic cleaning: Convert object columns to category if low cardinality
        for col in df.select_dtypes(include='object').columns:
            if df[col].nunique() < 20:
                df[col] = df[col].astype('category')
        return df
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return None

def get_column_types(df):
    """
    Returns a dictionary with lists of numeric and categorical columns.
    """
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    categorical_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
    return {
        'numeric': numeric_cols,
        'categorical': categorical_cols
    }

def clean_data(df):
    """
    Performs basic data cleaning.
    """
    # Drop duplicates
    df = df.drop_duplicates()
    return df
