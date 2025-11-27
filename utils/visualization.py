import plotly.express as px
import plotly.figure_factory as ff
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import streamlit as st

def plot_histogram(df, col):
    """Plots a histogram for a numeric column."""
    fig = px.histogram(df, x=col, marginal="box", title=f"Distribution of {col}")
    st.plotly_chart(fig, use_container_width=True)

def plot_bar_chart(df, col):
    """Plots a bar chart for a categorical column."""
    counts = df[col].value_counts().reset_index()
    counts.columns = [col, 'Count']
    fig = px.bar(counts, x=col, y='Count', title=f"Frequency of {col}")
    st.plotly_chart(fig, use_container_width=True)

def plot_correlation_heatmap(df, numeric_cols):
    """Plots a correlation heatmap."""
    if len(numeric_cols) < 2:
        st.warning("Not enough numeric columns for correlation heatmap.")
        return
    
    corr = df[numeric_cols].corr()
    fig = px.imshow(corr, text_auto=True, aspect="auto", title="Correlation Heatmap")
    st.plotly_chart(fig, use_container_width=True)

def plot_scatter(df, x_col, y_col, color_col=None):
    """Plots a scatter plot."""
    fig = px.scatter(df, x=x_col, y=y_col, color=color_col, title=f"{x_col} vs {y_col}")
    st.plotly_chart(fig, use_container_width=True)
    
def plot_boxplots(df, numeric_cols):
    """Plots boxplots for all numeric columns."""
    # Melt the dataframe to long format for boxplot
    if not numeric_cols:
        return
    
    # For performance, maybe just plot individual boxplots if too many columns
    # Or use a dropdown to select. For now, let's do a simple approach:
    # Allow user to select column in the UI, this function plots one.
    pass # Handled by plot_histogram with marginal="box"
