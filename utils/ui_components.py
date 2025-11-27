import streamlit as st

def section_header(title, subtitle=None):
    """
    Displays a styled section header.
    """
    st.markdown(f"""
    <div style="padding-top: 20px; padding-bottom: 10px;">
        <h2 style="color: #4F8BF9; margin-bottom: 0;">{title}</h2>
        {f'<p style="color: #888; font-size: 16px; margin-top: 5px;">{subtitle}</p>' if subtitle else ''}
    </div>
    <hr style="margin-top: 0; margin-bottom: 20px; border-top: 1px solid #ddd;">
    """, unsafe_allow_html=True)

def metric_card(title, value, description=None):
    """
    Displays a styled metric card.
    """
    st.markdown(f"""
    <div class="metric-card">
        <h3 style="margin: 0; font-size: 18px; color: #555;">{title}</h3>
        <p style="font-size: 28px; font-weight: bold; color: #333; margin: 10px 0;">{value}</p>
        {f'<p style="font-size: 14px; color: #888; margin: 0;">{description}</p>' if description else ''}
    </div>
    """, unsafe_allow_html=True)

def info_box(text):
    """
    Displays a styled info box.
    """
    st.markdown(f"""
    <div style="background-color: #e8f4f8; padding: 15px; border-radius: 8px; border-left: 5px solid #4F8BF9;">
        <p style="margin: 0; color: #333;">{text}</p>
    </div>
    """, unsafe_allow_html=True)
