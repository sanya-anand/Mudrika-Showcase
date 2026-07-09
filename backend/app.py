import sys
import os
import tempfile

# -----------------------------
# PROJECT ROOT SETUP
# -----------------------------
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(ROOT_DIR)

# -----------------------------
# FLASK IMPORTS
# -----------------------------
from flask import Flask, request, jsonify
from flask_cors import CORS

# -----------------------------
# PROJECT MODULES
# -----------------------------
from utils.audio_converter import convert_to_wav_16k
from asr.vosk_asr import transcribe_audio
from emotion.audio_emotion import detect_audio_emotion
from nlp.pipeline import NLPPipeline
from db.dao import get_animation_paths

# -----------------------------
# APP SETUP
# -----------------------------
app = Flask(__name__)
CORS(app)

nlp_pipeline = NLPPipeline()

# -----------------------------
# CLEAN ASR TEXT
# -----------------------------
def clean_asr_text(text):
    noise = {"ah", "uh", "um", "hmm"}
    words = text.lower().split()

    cleaned = []
    for w in words:
        if w in noise:
            continue
        if cleaned and cleaned[-1] == w:
            continue
        cleaned.append(w)

    return " ".join(cleaned)

# -----------------------------
# EMOTION FUSION (TEXT + AUDIO)
# -----------------------------
def fuse_emotions(text_emotion, audio_emotion):
    text_label = text_emotion.get("label", "neutral")
    text_conf = float(text_emotion.get("confidence", 0.0))

    audio_label = audio_emotion.get("label", "neutral")
    audio_intensity = float(audio_emotion.get("intensity", 0.0))

    # 1. If both agree
    if text_label == audio_label and text_label != "neutral":
        return {
            "label": text_label,
            "confidence": round((text_conf + audio_intensity) / 2, 3)
        }

    # 2. If conflict → choose higher confidence
    if text_label != audio_label:
        if text_conf >= audio_intensity:
            return {
                "label": text_label,
                "confidence": round(text_conf, 3)
            }
        else:
            return {
                "label": audio_label,
                "confidence": round(audio_intensity, 3)
            }

    # 3. fallback
    return {"label": "neutral", "confidence": 0.0}

# -----------------------------
# HEALTH CHECK
# -----------------------------
@app.route("/")
def home():
    return {"message": "Backend is running!"}

# -----------------------------
# MAIN API
# -----------------------------
@app.route("/process-audio", methods=["POST"])
def process_audio():
    input_path = None
    wav_path = None

    try:
        # -----------------------------
        # INPUT CHECK
        # -----------------------------
        if "audio" not in request.files:
            return jsonify({"error": "No audio file uploaded"}), 400

        audio_file = request.files["audio"]

        # -----------------------------
        # SAVE FILE
        # -----------------------------
        ext = os.path.splitext(audio_file.filename)[1]

        with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as tmp:
            input_path = tmp.name
            audio_file.save(input_path)

        # -----------------------------
        # CONVERT AUDIO
        # -----------------------------
        wav_path = convert_to_wav_16k(input_path)

        # -----------------------------
        # ASR
        # -----------------------------
        try:
            text = transcribe_audio(wav_path)
            text = clean_asr_text(text)
        except Exception as e:
            print("ASR error:", e)
            text = ""

        if not text.strip():
            return jsonify({
                "text": "",
                "tokens": [],
                "actions": [],
                "emotion": {"label": "neutral", "confidence": 0.0},
                "message": "No speech detected"
            })

        print("\nASR TEXT:", text)

        # -----------------------------
        # NLP
        # -----------------------------
        nlp_result = nlp_pipeline.run(text)

        tokens = nlp_result.get("asl_tokens", [])
        text_emotion = nlp_result.get(
            "text_emotion",
            {"label": "neutral", "confidence": 0.0}
        )

        if not tokens:
            tokens = text.split()

        print(" NLP TOKENS:", tokens)

        # -----------------------------
        # DB MAPPING
        # -----------------------------
        animation_map = get_animation_paths(tokens)

        actions = []
        missing = []

        print("ANIMATION MAP:", animation_map)

        for token in tokens:
            action = animation_map.get(token)

            if action:
                print(f"{token} → {action}")
                actions.append(action)
            else:
                print(f"⚠ {token} → fallback spelling")
                missing.append(token)

                for ch in token:
                    if ch.isalpha():
                        actions.append(ch)

        # -----------------------------
        # AUDIO EMOTION
        # -----------------------------
        audio_emotion = detect_audio_emotion(wav_path)

        # -----------------------------
        # FINAL EMOTION
        # -----------------------------
        final_emotion = fuse_emotions(text_emotion, audio_emotion)

        # -----------------------------
        # RESPONSE
        # -----------------------------
        response = {
            "text": text,
            "tokens": tokens,
            "actions": actions,
            "emotion": final_emotion,
            "debug": {
                "text_emotion": text_emotion,
                "audio_emotion": audio_emotion
            }
        }

        print("FINAL RESPONSE:", response)

        return jsonify(response)

    except Exception as e:
        print("ERROR:", str(e))
        return jsonify({
            "error": "Processing failed",
            "details": str(e)
        }), 500

    finally:
        # -----------------------------
        # CLEANUP
        # -----------------------------
        for path in [input_path, wav_path]:
            try:
                if path and os.path.exists(path):
                    os.remove(path)
            except Exception as e:
                print("⚠ Cleanup error:", e)

# -----------------------------
# RUN SERVER
# -----------------------------
if __name__ == "__main__":
    app.run(port=5000, debug=True)