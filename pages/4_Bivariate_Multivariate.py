import streamlit as st
import pandas as pd
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt
from utils.data_loader import get_column_types
from utils.ui_components import section_header

st.set_page_config(page_title="Bivariate & Multivariate Analysis", page_icon="🔗", layout="wide")

# Load Custom CSS
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

local_css("assets/style.css")

section_header("🔗 Bivariate & Multivariate Analysis", "Explore relationships between multiple variables.")

if 'df' in st.session_state and st.session_state['df'] is not None:
    df = st.session_state['df']
    types = get_column_types(df)
    
    # Correlation Heatmap
    st.subheader("🔥 Correlation Heatmap")
    if len(types['numeric']) > 1:
        corr_matrix = df[types['numeric']].corr()
        fig_corr = px.imshow(corr_matrix, text_auto=True, aspect="auto", color_continuous_scale='RdBu_r', title="Correlation Matrix")
        st.plotly_chart(fig_corr, use_container_width=True)
    else:
        st.info("Not enough numeric columns for correlation analysis.")
        
    st.markdown("---")
    
    # Scatter Plot
    st.subheader("📍 Interactive Scatter Plot")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        x_col = st.selectbox("X Axis", df.columns, index=0)
    with col2:
        y_col = st.selectbox("Y Axis", df.columns, index=1 if len(df.columns) > 1 else 0)
    with col3:
        color_col = st.selectbox("Color (Optional)", [None] + df.columns.tolist())
        
    if x_col and y_col:
        fig_scatter = px.scatter(df, x=x_col, y=y_col, color=color_col, title=f"{x_col} vs {y_col}", hover_data=df.columns)
        st.plotly_chart(fig_scatter, use_container_width=True)
        
    st.markdown("---")
    
    # Pairplot
    st.subheader("🕸️ Pairplot (Numeric Columns)")
    if len(types['numeric']) > 1:
        selected_cols = st.multiselect("Select Columns for Pairplot", types['numeric'], default=types['numeric'][:3])
        if len(selected_cols) > 1:
            if len(df) > 1000:
                st.warning("Dataset is large. Plotting a sample of 1000 rows for performance.")
                sample_df = df.sample(1000)
            else:
                sample_df = df
                
            fig_pair = px.scatter_matrix(sample_df, dimensions=selected_cols, color=color_col if color_col else None)
            st.plotly_chart(fig_pair, use_container_width=True)
        else:
            st.info("Select at least 2 columns.")
    else:
        st.info("Not enough numeric columns for pairplot.")

else:
    st.warning("Please upload a dataset first in the 'Upload Data' page.")
