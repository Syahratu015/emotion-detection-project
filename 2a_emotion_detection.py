import requests

def emotion_detector(text_to_analyze):
    url = "https://api.us-south.natural-language-understanding.watson.cloud.ibm.com/instances/YOUR_API/emotion"

    headers = {
        "Content-Type": "application/json"
    }

    data = {
        "text": text_to_analyze
    }

    response = requests.post(url, json=data, headers=headers)

    return response.json()
