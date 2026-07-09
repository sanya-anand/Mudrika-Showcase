from nlp.nlp_processor import NLPProcessor
from nlp.distilbert_emotion import DistilBERTEmotion


class NLPPipeline:
    def __init__(self):
        self.processor = NLPProcessor()
        self.bert_emotion = DistilBERTEmotion()

    def run(self, speech_text):
        try:
            if not speech_text or not str(speech_text).strip():
                return {
                    "success": False,
                    "original_text": speech_text,
                    "asl_tokens": [],
                    "text_emotion": {
                        "label": "neutral",
                        "confidence": 0.0
                    },
                    "error": "Empty input text"
                }

            # -----------------------------
            # 🧠 NLP PROCESSING
            # -----------------------------
            result = self.processor.process(speech_text)

            if not isinstance(result, dict):
                return {
                    "success": False,
                    "original_text": speech_text,
                    "asl_tokens": [],
                    "text_emotion": {
                        "label": "neutral",
                        "confidence": 0.0
                    },
                    "error": "Invalid NLP output"
                }

            tokens = result.get("asl_tokens", [])

            # -----------------------------
            # 😊 EMOTION (RULE + BERT)
            # -----------------------------
            rule_emotion = result.get(
                "text_emotion",
                {"label": "neutral", "confidence": 0.0}
            )

            bert_label, bert_conf = self.bert_emotion.predict(speech_text)

            # 🔥 FUSION LOGIC
            if bert_conf >= 0.7:
                final_emotion = {
                    "label": bert_label,
                    "confidence": bert_conf
                }
            else:
                final_emotion = rule_emotion

            # -----------------------------
            # 📤 FINAL OUTPUT
            # -----------------------------
            return {
                "success": True,
                "original_text": speech_text,
                "asl_tokens": tokens,
                "text_emotion": final_emotion,

                # 🔥 DEBUG (VERY USEFUL)
                "debug": {
                    "rule_emotion": rule_emotion,
                    "bert_emotion": {
                        "label": bert_label,
                        "confidence": bert_conf
                    }
                }
            }

        except Exception as e:
            return {
                "success": False,
                "original_text": speech_text,
                "asl_tokens": [],
                "text_emotion": {
                    "label": "neutral",
                    "confidence": 0.0
                },
                "error": str(e)
            }