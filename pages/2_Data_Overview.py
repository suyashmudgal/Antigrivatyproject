import streamlit as st
import pandas as pd
from utils.data_loader import get_column_types
from utils.analysis import get_basic_stats, get_missing_info
from utils.ui_components import section_header, metric_card

st.set_page_config(page_title="Data Overview", page_icon="📊", layout="wide")

# Load Custom CSS
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

local_css("assets/style.css")

section_header("📊 Data Overview", "Get a bird's eye view of your dataset.")

if 'df' in st.session_state and st.session_state['df'] is not None:
    df = st.session_state['df']
    
    # Basic Stats
    stats = get_basic_stats(df)
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        metric_card("Rows", stats['rows'], "Total observations")
    with col2:
        metric_card("Columns", stats['columns'], "Total features")
    with col3:
        metric_card("Duplicates", stats['duplicates'], "Duplicate rows found")
    with col4:
        metric_card("Memory", f"{stats['memory_usage']:.2f} MB", "Memory usage")
        
    st.markdown("---")
    
    # Data Types
    st.subheader("📌 Column Types")
    types = get_column_types(df)
    
    col1, col2 = st.columns(2)
    with col1:
        st.info(f"**Numeric Columns ({len(types['numeric'])}):**")
        st.write(", ".join(types['numeric']))
    with col2:
        st.info(f"**Categorical Columns ({len(types['categorical'])}):**")
        st.write(", ".join(types['categorical']))
        
    st.markdown("---")
    
    # Missing Values
    st.subheader("⚠️ Missing Values")
    missing_info = get_missing_info(df)
    
    if missing_info['Missing Values'].sum() > 0:
        col1, col2 = st.columns([1, 2])
        with col1:
            st.dataframe(missing_info[missing_info['Missing Values'] > 0], use_container_width=True)
        with col2:
            st.bar_chart(missing_info['Missing Values'])
    else:
        st.success("✅ No missing values found in the dataset!")
        
    st.markdown("---")
    
    # Head & Tail
    tab1, tab2 = st.tabs(["First 5 Rows", "Last 5 Rows"])
    with tab1:
        st.dataframe(df.head(), use_container_width=True)
    with tab2:
        st.dataframe(df.tail(), use_container_width=True)

else:
    st.warning("Please upload a dataset first in the 'Upload Data' page.")
