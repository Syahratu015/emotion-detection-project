import unittest
from emotion_detection import emotion_detector

class TestEmotionDetection(unittest.TestCase):

    def test_joy(self):
        result = emotion_detector("I am happy")
        self.assertEqual(result["dominant_emotion"], "joy")

    def test_sad(self):
        result = emotion_detector("I am sad")
        self.assertEqual(result["dominant_emotion"], "sadness")

    def test_empty(self):
        result = emotion_detector("")
        self.assertIsNone(result["dominant_emotion"])

if __name__ == "__main__":
    unittest.main()