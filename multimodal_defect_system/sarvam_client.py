import requests

SARVAM_API_KEY = "sk_c2xkpbll_3FUCPkAsaCel8smrHMCaYfgo"
SARVAM_STT_URL = "https://api.sarvam.ai/speech-to-text"
SARVAM_CHAT_URL = "https://api.sarvam.ai/v1/chat/completions"

def speech_to_text(audio_file_path):
    headers = {
        "api-subscription-key": SARVAM_API_KEY
    }

    import os
    with open(audio_file_path, "rb") as f:
        filename = os.path.basename(audio_file_path)
        files = {"file": (filename, f, "audio/wav")}
        data = {"model": "saaras:v3"} # Recommended model
        response = requests.post(SARVAM_STT_URL, headers=headers, files=files, data=data)

    if response.status_code == 200:
        return response.json()
    else:
        print("STT Error:", response.text)
        with open('stt_error_debug.log', 'w', encoding='utf-8') as err_f:
            err_f.write(response.text)
        return None


def analyze_sentiment(text):
    headers = {
        "api-subscription-key": SARVAM_API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "model": "sarvam-30b",
        "messages": [
            {
                "role": "user",
                "content": f"Analyze the sentiment of this text and output a JSON with a single key 'sentiment' having value 'positive', 'negative', or 'neutral'. Respond ONLY with valid JSON. Text: {text}"
            }
        ]
    }

    response = requests.post(SARVAM_CHAT_URL, headers=headers, json=payload)

    if response.status_code == 200:
        res_json = response.json()
        try:
            content = res_json["choices"][0]["message"]["content"]
            # The model might return ```json ... ``` but we can try to parse it directly
            # For robustness we can just check if "negative" or "positive" is in the content
            return {"sentiment": "negative" if "negative" in content.lower() else ("positive" if "positive" in content.lower() else "neutral")}
        except Exception as e:
            return {"sentiment": "neutral"}

    else:
        print("Sentiment Error:", response.text)
        return {"sentiment": "neutral"}