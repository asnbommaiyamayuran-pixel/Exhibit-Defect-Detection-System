import requests

SARVAM_API_KEY = "sk_c2xkpbll_3FUCPkAsaCel8smrHMCaYfgo"
SARVAM_STT_URL = "https://api.sarvam.ai/v1/speech-to-text"
SARVAM_SENTIMENT_URL = "https://api.sarvam.ai/v1/text-analysis"

def speech_to_text(audio_file_path):
    headers = {
        "Authorization": f"Bearer {SARVAM_API_KEY}"
    }

    with open(audio_file_path, "rb") as f:
        files = {"file": f}
        response = requests.post(SARVAM_STT_URL, headers=headers, files=files)

    if response.status_code == 200:
        return response.json()
    else:
        print("STT Error:", response.text)
        return None


def analyze_sentiment(text):
    headers = {
        "Authorization": f"Bearer {SARVAM_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "text": text
    }

    response = requests.post(SARVAM_SENTIMENT_URL, headers=headers, json=payload)

    if response.status_code == 200:
        return response.json()
    else:
        print("Sentiment Error:", response.text)
        return None