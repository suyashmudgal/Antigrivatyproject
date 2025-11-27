import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.figure_factory as ff
from utils.data_loader import get_column_types
from utils.ui_components import section_header

st.set_page_config(page_title="Univariate Analysis", page_icon="📈", layout="wide")

# Load Custom CSS
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

local_css("assets/style.css")

section_header("📈 Univariate Analysis", "Analyze the distribution of individual features.")

if 'df' in st.session_state and st.session_state['df'] is not None:
    df = st.session_state['df']
    types = get_column_types(df)
    
    col_type = st.radio("Select Column Type", ["Numeric", "Categorical"], horizontal=True)
    
    if col_type == "Numeric":
        if types['numeric']:
            selected_col = st.selectbox("Select Numeric Column", types['numeric'])
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Histogram")
                fig_hist = px.histogram(df, x=selected_col, marginal="box", title=f"Distribution of {selected_col}")
                st.plotly_chart(fig_hist, use_container_width=True)
                
            with col2:
                st.subheader("Violin Plot")
                fig_violin = px.violin(df, y=selected_col, box=True, points="all", title=f"Violin Plot of {selected_col}")
                st.plotly_chart(fig_violin, use_container_width=True)
                
            st.subheader("Statistical Summary")
            st.write(df[selected_col].describe().T)
            
        else:
            st.warning("No numeric columns found.")
            
    elif col_type == "Categorical":
        if types['categorical']:
            selected_col = st.selectbox("Select Categorical Column", types['categorical'])
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Count Plot")
                fig_count = px.histogram(df, x=selected_col, color=selected_col, title=f"Count Plot of {selected_col}")
                st.plotly_chart(fig_count, use_container_width=True)
                
            with col2:
                st.subheader("Frequency Table")
                freq_table = df[selected_col].value_counts().reset_index()
                freq_table.columns = [selected_col, 'Count']
                freq_table['Percentage'] = (freq_table['Count'] / len(df)) * 100
                st.dataframe(freq_table, use_container_width=True)
                
        else:
            st.warning("No categorical columns found.")

else:
    st.warning("Please upload a dataset first in the 'Upload Data' page.")
