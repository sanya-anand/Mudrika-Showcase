# nlp/emotion_detector.py

class EmotionDetector:

    def __init__(self):

        self.emotion_words = {

            "happy": [
                "happy", "great", "good", 
                "fantastic", "wonderful", "love",
                "like", "hello", "hi"
            ],

            "sad": [
                "sad", "unhappy", "cry", "depressed",
                "bad", "failed", "lost",
                "sorry"
            ],

            "angry": [
                "angry", "mad", "furious",
                "annoyed", "hate"
            ],

            "excited": [
                "excited", "thrilled", "amazing", "awesome"
            ]
        }

        self.emotion_phrases = {

            "happy": [
                "i had a great day",
                "today was great",
                "i feel good",
                "this is wonderful",
                "i like you",
                "hello i am"
            ],

            "sad": [
                "i failed",
                "i lost",
                "today was bad",
                "i feel terrible",
                "i am sorry",
                "im sorry"
            ],

            "angry": [
                "i hate this",
                "this makes me angry",
                "i am very mad",
                "i dont like this",
                "i don't like this"
            ],

            "excited": [
                "i cant wait",
                "this is amazing",
                "i am so excited",
                "this is awesome"
            ]
        }

        # 🔥 negation words
        self.negations = {"not", "no", "never", "dont", "don't", "cannot"}

    # -----------------------------
    # 🎯 EMOTION DETECTION
    # -----------------------------
    def detect_emotion(self, text):

        text = text.lower()

        # -----------------------------
        # 🔥 1. STRONG PHRASE MATCH
        # -----------------------------
        for emotion, phrases in self.emotion_phrases.items():
            for phrase in phrases:
                if phrase in text:
                    return emotion, 0.95

        # -----------------------------
        # 🔥 2. NEGATION CHECK
        # -----------------------------
        has_negation = any(n in text for n in self.negations)

        # -----------------------------
        # 🔥 3. WORD-LEVEL SCORING
        # -----------------------------
        scores = {
            "happy": 0,
            "sad": 0,
            "angry": 0,
            "excited": 0
        }

        for emotion, words in self.emotion_words.items():
            for word in words:
                if word in text:
                    scores[emotion] += 1

        # -----------------------------
        # 🔥 4. APPLY NEGATION LOGIC
        # -----------------------------
        if has_negation:
            # flip positive emotions
            scores["sad"] += scores["happy"]
            scores["happy"] = 0

            scores["sad"] += scores["excited"]
            scores["excited"] = 0

        # -----------------------------
        # 🔥 5. SELECT BEST EMOTION
        # -----------------------------
        best_emotion = max(scores, key=scores.get)

        if scores[best_emotion] > 0:
            confidence = min(0.85, 0.6 + scores[best_emotion] * 0.1)
            return best_emotion, confidence

        return "neutral", 0.60