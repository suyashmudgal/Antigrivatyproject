import streamlit as st
import pandas as pd
from utils.data_loader import get_column_types
from utils.analysis import get_basic_stats, get_missing_info, detect_outliers
from utils.ui_components import section_header, info_box

st.set_page_config(page_title="Insights Summary", page_icon="📝", layout="wide")

# Load Custom CSS
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

local_css("assets/style.css")

section_header("📝 Intelligent Insights Summary", "Automated report of your dataset's key characteristics.")

if 'df' in st.session_state and st.session_state['df'] is not None:
    df = st.session_state['df']
    types = get_column_types(df)
    stats = get_basic_stats(df)
    missing_info = get_missing_info(df)
    
    # 1. Dataset Health
    st.subheader("1. Dataset Health")
    health_score = 100
    deductions = []
    
    if stats['duplicates'] > 0:
        deduction = 5
        health_score -= deduction
        deductions.append(f"Contains {stats['duplicates']} duplicate rows (-{deduction}%)")
        
    missing_count = missing_info['Missing Values'].sum()
    if missing_count > 0:
        deduction = min(20, int(missing_info['Percentage'].max()))
        health_score -= deduction
        deductions.append(f"Contains missing values (Max {missing_info['Percentage'].max():.1f}% in a column) (-{deduction}%)")
        
    st.progress(health_score / 100)
    st.caption(f"Health Score: {health_score}/100")
    
    if deductions:
        for d in deductions:
            st.warning(d)
    else:
        st.success("Dataset is clean and healthy!")
        
    st.markdown("---")
    
    # 2. Key Findings
    st.subheader("2. Key Findings")
    
    # Numeric Insights
    if types['numeric']:
        st.markdown("##### 🔢 Numeric Features")
        outliers = detect_outliers(df, types['numeric'])
        total_outliers = sum(outliers.values())
        
        st.write(f"- **Feature Count:** {len(types['numeric'])} numeric columns.")
        st.write(f"- **Outliers:** Detected {total_outliers} potential outliers across the dataset.")
        
        # Correlation
        if len(types['numeric']) > 1:
            corr_matrix = df[types['numeric']].corr().abs()
            high_corr = corr_matrix.unstack().sort_values(ascending=False)
            high_corr = high_corr[high_corr < 1.0] # Remove self-correlation
            
            if not high_corr.empty:
                top_corr = high_corr.head(1)
                st.write(f"- **Highest Correlation:** `{top_corr.index[0][0]}` and `{top_corr.index[0][1]}` are strongly correlated ({top_corr.values[0]:.2f}).")
    
    # Categorical Insights
    if types['categorical']:
        st.markdown("##### 🔤 Categorical Features")
        st.write(f"- **Feature Count:** {len(types['categorical'])} categorical columns.")
        
        for col in types['categorical'][:3]: # Limit to top 3
            unique_count = df[col].nunique()
            st.write(f"- **{col}:** Has {unique_count} unique values.")
            
    st.markdown("---")
    
    # 3. Recommendations
    st.subheader("3. Recommendations")
    
    recommendations = []
    
    if missing_count > 0:
        recommendations.append("Consider imputing missing values or dropping rows/columns with excessive missing data.")
        
    if stats['duplicates'] > 0:
        recommendations.append("Remove duplicate rows to avoid bias in analysis.")
        
    if types['numeric'] and total_outliers > 0:
        recommendations.append("Investigate outliers to determine if they are data errors or significant anomalies.")
        
    if not recommendations:
        recommendations.append("Proceed with modeling or further in-depth analysis.")
        
    for i, rec in enumerate(recommendations, 1):
        info_box(f"**{i}.** {rec}")

else:
    st.warning("Please upload a dataset first in the 'Upload Data' page.")
