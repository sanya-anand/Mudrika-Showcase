import re

from nlp.asl_rules import remove_stop_words, asl_reorder
from nlp.emotion_detector import EmotionDetector


class NLPProcessor:
    def __init__(self):
        self.emotion_detector = EmotionDetector()

        self.gloss_map = {
            "hi": "hello",
            "hey": "hello",
            "helps": "help",
            "helping": "help",
            "helped": "help",
        }

        self.drop_tokens = {"that"}

    # -----------------------------
    # 🧹 CLEAN TEXT
    # -----------------------------
    def clean_text(self, text):
        text = text.lower()

        contractions = {
            "i'm": "i am",
            "you're": "you are",
            "he's": "he is",
            "she's": "she is",
            "it's": "it is",
            "don't": "do not",
            "can't": "cannot",
            "won't": "will not"
        }

        for c, full in contractions.items():
            text = text.replace(c, full)

        # 🔥 handle phrase EARLY (CRITICAL)
        if "do not like" in text:
            text = text.replace("do not like", "dont_like")

        # remove punctuation
        text = re.sub(r"[^\w\s]", "", text)

        # remove fillers (safe now)
        fillers = ["um", "uh"]
        for f in fillers:
            text = text.replace(f, "")

        return text.strip()

    # -----------------------------
    # 🔤 TOKENIZE
    # -----------------------------
    def tokenize(self, text):
        return text.split()

    # -----------------------------
    # 🧠 NORMALIZE GLOSSES
    # -----------------------------
    def normalize_glosses(self, tokens):
        normalized = []
        i = 0

        while i < len(tokens):

            # restore phrase
            if tokens[i] == "dont_like":
                normalized.append("don't like")
                i += 1
                continue

            # existing phrase
            if i + 2 < len(tokens) and tokens[i:i+3] == ["hard", "of", "hearing"]:
                normalized.append("hard_of_hearing")
                i += 3
                continue

            token = tokens[i]

            if token in self.drop_tokens:
                i += 1
                continue

            token = self.gloss_map.get(token, token)

            # normalize "i"
            if token == "i":
                token = "I"

            normalized.append(token)
            i += 1

        # remove duplicates
        final_tokens = []
        for t in normalized:
            if not final_tokens or final_tokens[-1] != t:
                final_tokens.append(t)

        return final_tokens

    # -----------------------------
    # 🚀 MAIN PROCESS
    # -----------------------------
    def process(self, text):
        clean = self.clean_text(text)

        tokens = self.tokenize(clean)

        # 🔥 stopword removal (protect phrase)
        tokens = [
            t if t == "dont_like" else t
            for t in remove_stop_words(tokens)
        ]

        tokens = asl_reorder(tokens)
        tokens = self.normalize_glosses(tokens)

        # emotion detection
        emotion, confidence = self.emotion_detector.detect_emotion(clean)

        return {
            "original_text": text,
            "clean_text": clean,
            "asl_tokens": tokens,
            "text_emotion": {
                "label": emotion,
                "confidence": confidence
            }
        }