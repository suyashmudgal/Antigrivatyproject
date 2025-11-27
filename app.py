import streamlit as st

# Page Config
st.set_page_config(
    page_title="AI Data Explorer",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load Custom CSS
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

local_css("assets/style.css")

# Main Page Content
st.title("🔍 AI Data Explorer")
st.markdown("### Unlock Hidden Insights from Your Data with AI-Powered EDA")

st.markdown("""
<div style="background-color: #1E1E1E; padding: 30px; border-radius: 10px; border: 1px solid #333; margin-bottom: 30px;">
    <h3 style="color: #4F8BF9; margin-top: 0;">Welcome to the Next-Gen Data Analysis Platform</h3>
    <p style="color: #CCC; font-size: 16px; line-height: 1.6;">
        This tool automates the Exploratory Data Analysis (EDA) process, providing you with deep, human-readable insights 
        and advanced visualizations in seconds. Simply upload your dataset and let the AI handle the rest.
    </p>
    <ul style="color: #CCC; font-size: 16px; line-height: 1.6;">
        <li><strong>Automated Data Profiling:</strong> Instant overview of your dataset's health.</li>
        <li><strong>Advanced Visualizations:</strong> Interactive plots for univariate and multivariate analysis.</li>
        <li><strong>Smart Outlier Detection:</strong> Identify anomalies using statistical methods.</li>
        <li><strong>AI-Driven Insights:</strong> Get summary reports and actionable findings.</li>
    </ul>
</div>
""", unsafe_allow_html=True)

st.info("👈 Start by uploading your dataset in the **Upload Data** page from the sidebar.")

# Footer
st.markdown("---")
st.markdown(
    """
    <div style="text-align: center; color: #666;">
        <p>Built with ❤️ using Streamlit | AI Data Explorer MVP</p>
    </div>
    """,
    unsafe_allow_html=True
)
