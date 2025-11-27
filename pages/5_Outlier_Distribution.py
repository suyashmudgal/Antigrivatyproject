import streamlit as st
import pandas as pd
import plotly.express as px
from utils.data_loader import get_column_types
from utils.analysis import detect_outliers
from utils.ui_components import section_header

st.set_page_config(page_title="Outlier & Distribution", page_icon="📉", layout="wide")

# Load Custom CSS
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

local_css("assets/style.css")

section_header("📉 Outlier & Distribution Analysis", "Identify anomalies and understand data spread.")

if 'df' in st.session_state and st.session_state['df'] is not None:
    df = st.session_state['df']
    types = get_column_types(df)
    
    if types['numeric']:
        # Outlier Summary
        st.subheader("🚨 Outlier Detection (IQR Method)")
        outliers = detect_outliers(df, types['numeric'])
        
        outlier_data = []
        for col, count in outliers.items():
            if count > 0:
                outlier_data.append({'Column': col, 'Outlier Count': count, 'Percentage': (count/len(df))*100})
        
        outlier_df = pd.DataFrame(outlier_data)
        
        if not outlier_df.empty:
            outlier_df = outlier_df.sort_values(by='Outlier Count', ascending=False)
            
            col1, col2 = st.columns([1, 2])
            with col1:
                st.dataframe(outlier_df, use_container_width=True)
            with col2:
                fig_outlier = px.bar(outlier_df, x='Column', y='Outlier Count', title="Outliers per Column", color='Outlier Count')
                st.plotly_chart(fig_outlier, use_container_width=True)
                
            st.markdown("---")
            
            # Deep Dive
            st.subheader("🔍 Outlier Deep Dive")
            selected_outlier_col = st.selectbox("Select Column to Visualize Outliers", outlier_df['Column'])
            
            col1, col2 = st.columns(2)
            with col1:
                fig_box = px.box(df, y=selected_outlier_col, title=f"Box Plot of {selected_outlier_col}")
                st.plotly_chart(fig_box, use_container_width=True)
            with col2:
                fig_hist = px.histogram(df, x=selected_outlier_col, marginal="box", title=f"Distribution of {selected_outlier_col}")
                st.plotly_chart(fig_hist, use_container_width=True)
                
        else:
            st.success("✅ No significant outliers detected using IQR method.")
            
    else:
        st.warning("No numeric columns found for outlier analysis.")

else:
    st.warning("Please upload a dataset first in the 'Upload Data' page.")
