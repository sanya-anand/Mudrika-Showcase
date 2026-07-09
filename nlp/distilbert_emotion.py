# nlp/distilbert_emotion.py

from transformers import pipeline


class DistilBERTEmotion:
    def __init__(self):
        try:
            self.classifier = pipeline(
                "text-classification",
                model="bhadresh-savani/distilbert-base-uncased-emotion",
                return_all_scores=True
            )
            self.available = True
        except Exception as e:
            print("⚠ DistilBERT load failed:", e)
            self.available = False

        # Map model labels → your system labels
        self.label_map = {
            "joy": "happy",
            "sadness": "sad",
            "anger": "angry",
            "surprise": "excited",
            "fear": "sad",
            "love": "happy"
        }

    # -----------------------------
    # 🧹 CLEAN INPUT
    # -----------------------------
    def preprocess(self, text):
        if not text:
            return ""
        return text.lower().strip()

    # -----------------------------
    # 🎯 PREDICT EMOTION
    # -----------------------------
    def predict(self, text):
        if not self.available:
            return "neutral", 0.0

        text = self.preprocess(text)

        if not text:
            return "neutral", 0.0

        try:
            results = self.classifier(text)

            # 🔥 Handle BOTH output formats safely
            if isinstance(results, list) and len(results) > 0:
                if isinstance(results[0], list):
                    results = results[0]   # nested list
                elif isinstance(results[0], dict):
                    results = results     # already flat

            best_label = "neutral"
            best_score = 0.0

            for r in results:
                label = self.label_map.get(r.get("label"), "neutral")
                score = float(r.get("score", 0))

                if score > best_score:
                    best_label = label
                    best_score = score

            if any(word in text for word in ["awesome", "amazing", "wow", "fantastic"]):
                return "excited", max(best_score, 0.9)

            return best_label, round(best_score, 3)

        except Exception as e:
            print("⚠ DistilBERT prediction error:", e)
            return "neutral", 0.0