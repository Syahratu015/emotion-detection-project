from flask import Flask, request
from emotion_detection import emotion_detector

app = Flask(__name__)

@app.route("/emotionDetector")
def emotion_api():
    text = request.args.get("textToAnalyze")

    if not text or text.strip() == "":
        return "Invalid input! No text provided."

    result = emotion_detector(text)

    if result["dominant_emotion"] is None:
        return "Invalid text! Please try again."

    return result

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)