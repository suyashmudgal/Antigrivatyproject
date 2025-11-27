import streamlit as st
import pandas as pd
from utils.data_loader import load_data
from utils.ui_components import section_header, info_box

st.set_page_config(page_title="Upload Data", page_icon="📂", layout="wide")

# Load Custom CSS
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

local_css("assets/style.css")

section_header("📂 Upload Your Dataset", "Start your analysis by uploading a CSV file.")

uploaded_file = st.file_uploader("Choose a CSV file", type=['csv'])

if uploaded_file is not None:
    with st.spinner("Loading data..."):
        df = load_data(uploaded_file)
        
    if df is not None:
        st.session_state['df'] = df
        st.success("File uploaded successfully!")
        
        col1, col2 = st.columns([1, 2])
        
        with col1:
            info_box(f"""
            **Filename:** {uploaded_file.name}<br>
            **File Size:** {uploaded_file.size / 1024:.2f} KB
            """)
            
        with col2:
            st.markdown("### Data Preview")
            st.dataframe(df.head(), use_container_width=True)
            
        st.markdown(f"**Shape:** {df.shape[0]} rows × {df.shape[1]} columns")
        
        st.info("👉 Navigate to **Data Overview** to explore the dataset details.")
    else:
        st.error("Failed to load data. Please check the file format.")
else:
    if 'df' in st.session_state and st.session_state['df'] is not None:
        st.info("Using previously uploaded data.")
        st.dataframe(st.session_state['df'].head(), use_container_width=True)
