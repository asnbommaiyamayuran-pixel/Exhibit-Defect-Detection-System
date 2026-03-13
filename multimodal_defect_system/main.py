import time
from audio.capture import record_chunk, save_audio
from audio.vad import apply_vad
from audio.utils import normalize_audio
from sarvam_client import speech_to_text, analyze_sentiment

LOG_FOLDER = "logs/"

def run_pipeline():
    while True:
        timestamp = int(time.time())
        filename = f"{LOG_FOLDER}audio_{timestamp}.wav"

        print("Recording...")
        audio = record_chunk(duration=10)

        print("Applying VAD...")
        speech_audio = apply_vad(audio)

        if speech_audio is not None:
            speech_audio = normalize_audio(speech_audio)
            save_audio(speech_audio, filename)
            print(f"Saved speech file: {filename}")

            # Step 1: Speech to text
            stt_result = speech_to_text(filename)

            if stt_result:
                transcript = stt_result.get("text", "")
                print("Transcript:", transcript)

                # Step 2: Sentiment
                sentiment_result = analyze_sentiment(transcript)

                if sentiment_result:
                    print("Sentiment:", sentiment_result)
        else:
            print("No speech detected")

if __name__ == "__main__":
    run_pipeline()