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
    result = response.json()

    emotions = result['emotion']['document']['emotion']

    dominant_emotion = max(emotions, key=emotions.get)

    return {
        "anger": emotions["anger"],
        "disgust": emotions["disgust"],
        "fear": emotions["fear"],
        "joy": emotions["joy"],
        "sadness": emotions["sadness"],
        "dominant_emotion": dominant_emotion
    }
