"""
This module provides a Flask-based web server for emotion detection.
It receives text input and returns the analyzed emotions using the Watson NLP library.
"""
from flask import Flask, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask(__name__)

@app.route('/emotionDetector')
def emotion_api():
    """
    Analyzes the text provided in the request arguments and returns emotion scores.
    """
    text = request.args.get('textToAnalyze')

    if not text or text.strip() == "":
        return "Invalid input"

    return emotion_detector(text)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)