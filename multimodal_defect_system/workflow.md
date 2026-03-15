---
description: Video to Audio Defect Anomaly Detection Workflow
---
# Workflow: Video -> Audio -> Defect Anomaly Detection

This workflow outlines how the Exhibit Voice Defect Detection System processes video inputs to identify anomalies based on audio content.

## Steps

1. **Video Ingestion**
   - The system receives a video file (e.g., from a CCTV camera feed or user upload) via the Streamlit interface.
   
2. **Audio Extraction**
   - Using `moviepy`, the system separates the audio track from the video file.
   - The audio is exported as a temporary `.wav` file for standard processing.

3. **Speech-to-Text (Transcription)**
   - The `.wav` file is sent to the **Sarvam AI Speech-to-Text API**.
   - The API returns a text transcript of any speech detected in the audio.

4. **Sentiment Analysis**
   - The transcript is processed through the **Sarvam AI Text-Analysis (Sentiment) API**.
   - The API categorizes the sentiment of the speech (e.g., Positive, Neutral, Negative) or provides confidence scores.

5. **Deviation Score Calculation**
   - An anomaly/deviation score (0.0 to 1.0) is calculated based on:
     - **Sentiment Base:** Negative sentiment yields a higher deviation score, while positive/neutral yield lower scores.
     - **Keyword Heuristics:** The transcript is parsed for critical anomaly keywords (e.g., "help", "break", "steal", "fire"). Presence of these keywords multiplies or adds to the deviation score.
   
6. **Output & Alerting**
   - The system outputs the final **Deviation Score**.
   - In a production CCTV setup, a score exceeding a specific threshold (e.g., `> 0.7`) triggers an anomaly alert for the exhibit defect detection system.
