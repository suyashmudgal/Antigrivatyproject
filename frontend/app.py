import streamlit as st
from utils import upload_file, analyze_document
import pandas as pd
import time

st.set_page_config(
    page_title="AI Document Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Document Analyzer")
st.markdown("Upload your documents (PDF) to extract insights, statistics, and more.")

# Sidebar
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Home", "History"])

if page == "Home":
    st.header("Upload Document")
    
    uploaded_file = st.file_uploader("Choose a PDF file", type=['pdf'])
    
    if uploaded_file is not None:
        if st.button("Analyze Document"):
            with st.spinner("Uploading and Analyzing..."):
                # 1. Upload
                upload_response = upload_file(uploaded_file)
                
                if 'error' in upload_response:
                    st.error(f"Upload failed: {upload_response['error']}")
                else:
                    file_id = upload_response['file_id']
                    st.success(f"Uploaded successfully! File ID: {file_id}")
                    
                    # 2. Analyze
                    analysis_result = analyze_document(file_id)
                    
                    if 'error' in analysis_result:
                        st.error(f"Analysis failed: {analysis_result['error']}")
                    else:
                        st.session_state['last_analysis'] = analysis_result
                        st.success("Analysis Complete!")
                        st.balloons()
                        
                        # Display Results immediately
                        st.divider()
                        st.subheader("Analysis Results")
                        
                        col1, col2, col3 = st.columns(3)
                        col1.metric("Word Count", analysis_result.get('word_count', 0))
                        col2.metric("Questions Found", analysis_result.get('num_questions', 0))
                        col3.metric("Extraction Method", analysis_result.get('extraction_method', 'N/A'))
                        
                        st.subheader("Top Words")
                        top_words = analysis_result.get('top_words', [])
                        if top_words:
                            df_words = pd.DataFrame(top_words, columns=['Word', 'Frequency'])
                            st.bar_chart(df_words.set_index('Word'))
                        
                        st.subheader("Extracted Questions")
                        questions = analysis_result.get('questions', [])
                        for i, q in enumerate(questions, 1):
                            st.markdown(f"**{i}.** {q}")

elif page == "History":
    # This will be handled by pages/history.py if using multi-page app, 
    # but for simple structure we can import here or redirect.
    # Let's keep it simple and use this file as the main entry and import history logic if needed,
    # or just implement it here for MVP.
    
    from utils import get_history
    st.header("Analysis History")
    
    history = get_history()
    
    if not history:
        st.info("No history found.")
    else:
        df = pd.DataFrame(history)
        st.dataframe(df)
