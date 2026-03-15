import streamlit as st
import tempfile
import os
from main import process_video_for_anomaly

st.set_page_config(page_title="Exhibit Voice Anomaly Detection", layout="wide", page_icon="🎙️")

st.title("🎙️ Exhibit Voice Defect Detection System")
st.markdown("Upload a CCTV or exhibition video to analyze the audio for anomalous events (e.g., breaking glass, distress calls).")

st.markdown("---")

uploaded_file = st.file_uploader("Upload Video File", type=["mp4", "avi", "mov", "mkv", "webm"])

if uploaded_file is not None:
    st.video(uploaded_file)
    
    if st.button("Analyze Audio for Anomalies", type="primary"):
        with st.spinner("Processing video... Extracting audio and analyzing with Sarvam AI..."):
            # Save uploaded file to a temporary file
            with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") as tmp_vid:
                tmp_vid.write(uploaded_file.read())
                tmp_vid_path = tmp_vid.name
                
            try:
                result = process_video_for_anomaly(tmp_vid_path)
                
                st.markdown("---")
                st.subheader("Analysis Results")
                
                if result.get("error"):
                    st.error(f"Error during processing: {result['error']}")
                else:
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown("### Extracted Transcript")
                        transcript = result.get("transcript")
                        if transcript:
                            st.info(f'"{transcript}"')
                        else:
                            st.info("No speech detected.")
                        
                        st.markdown("### Sentiment Analysis")
                        sentiment = result.get("sentiment")
                        if sentiment:
                            st.json(sentiment)
                        else:
                            st.warning("Sentiment analysis failed or returned empty.")
                            
                    with col2:
                        st.markdown("### Anomaly Assessment")
                        
                        score = result.get("deviation_score", 0.0)
                        
                        # Display Score Card based on deviation score
                        if score > 0.6:
                            st.error(f"## Deviation Score: {score:.2f}\n**🔴 CRITICAL ANOMALY DETECTED**")
                        elif score > 0.3:
                            st.warning(f"## Deviation Score: {score:.2f}\n**🟠 WARNING - REVIEW NEEDED**")
                        else:
                            st.success(f"## Deviation Score: {score:.2f}\n**🟢 STATUS: NORMAL**")
                            
                        st.markdown("---")
                        
                        if result.get("keywords_found"):
                            st.markdown("**Alert Keywords Detected In Audio:**")
                            for kw in result["keywords_found"]:
                                st.markdown(f"- ⚠️ `{kw}`")
                        else:
                            st.markdown("*No dangerous keywords detected.*")
                            
            except Exception as e:
                st.error(f"An unexpected error occurred: {e}")
            finally:
                if os.path.exists(tmp_vid_path):
                    try:
                        os.remove(tmp_vid_path)
                    except:
                        pass
