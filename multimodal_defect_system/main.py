import time
import os
from moviepy import VideoFileClip
from sarvam_client import speech_to_text, analyze_sentiment

LOG_FOLDER = r"D:\agentic ai\Exhibit-Voice-Defect-Detection-System\videos"
if not os.path.exists(LOG_FOLDER):
    os.makedirs(LOG_FOLDER)

# Anomaly keywords that strongly indicate a defect/issue in the exhibit
ANOMALY_KEYWORDS = [
    "help", "stop", "steal", "breaking", "smash", "fire", 
    "broken", "thief", "thieves", "run", "damage", "crash",
    "emergency", "police", "knife", "gun", "rob", "stolen"
]

def calculate_deviation_score(transcript, sentiment_result):
    text = str(transcript).lower() if transcript else ""
    score = 0.1  # Base normal score (some random ambient noise)
    keywords_found = []
    
    for kw in ANOMALY_KEYWORDS:
        if kw in text:
            keywords_found.append(kw)
            score += 0.3  # Add 0.3 for each dangerous keyword
            
    # Adjust score based on sentiment if available
    if sentiment_result and isinstance(sentiment_result, dict):
        # We handle expected formats or nested objects 
        # (Based on the previous error: 'unauthorized', we just safely get standard fields if it succeeded)
        # If it failed, it just won't add any score from sentiment
        sentiment_label = str(sentiment_result.get("sentiment", "")).lower()
        if "negative" in sentiment_label:
            score += 0.4
        elif "positive" in sentiment_label:
            val = max(0, score - 0.2)
            score = val
                
    # Normalize score between 0.0 and 1.0
    score = min(max(score, 0.0), 1.0)
    return score, keywords_found

def process_video_for_anomaly(video_path):
    print(f"Processing video: {video_path}")
    timestamp = int(time.time())
    audio_path = os.path.join(LOG_FOLDER, f"extracted_audio_{timestamp}.wav")
    
    try:
        video = VideoFileClip(video_path)
        if video.audio is None:
            return {"transcript": "", "deviation_score": 0.0, "error": "No audio track found in video."}
            
        print("Extracting audio from video...")
        video.audio.write_audiofile(audio_path, logger=None)
        
        print("Sending audio to Sarvam STT API...")
        # 1. Speech to Text
        stt_result = speech_to_text(audio_path)
        transcript = ""
        
        if stt_result:
            transcript = stt_result.get("text", stt_result.get("transcript", ""))
            
        print(f"Transcript received: {transcript}")
            
        print("Sending transcript to Sarvam Sentiment Analysis API...")
        # 2. Sentiment Analysis
        sentiment_result = None
        if transcript:
            sentiment_result = analyze_sentiment(transcript)
            
        # 3. Compute Deviation Score
        score, keywords = calculate_deviation_score(transcript, sentiment_result)
        
        print(f"Final Deviation Score: {score}")
        
        return {
            "transcript": transcript,
            "sentiment": sentiment_result,
            "deviation_score": score,
            "keywords_found": keywords
        }
        
    except Exception as e:
        print(f"Error processing video: {e}")
        return {"transcript": "", "deviation_score": 0.0, "error": str(e)}
        
    finally:
        # Cleanup video object to release file handle
        try:
            if 'video' in locals():
                video.close()
        except:
            pass
            
        # We remove temp audio file to save space
        if os.path.exists(audio_path):
            try:
                os.remove(audio_path)
            except Exception as e:
                print(f"Could not remove temp audio file {audio_path}: {e}")

if __name__ == "__main__":
    print("Testing pipeline with dummy data...")
    # Dummy mock test if run directly
    ts = "someone is breaking the glass and stealing"
    score, kw = calculate_deviation_score(ts, {"sentiment": "negative"})
    print(f"Transcript: '{ts}'")
    print(f"Keywords Found: {kw}")
    print(f"Deviation Score: {score}")