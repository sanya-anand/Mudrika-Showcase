import librosa
import numpy as np


def detect_audio_emotion(path):
    try:
        # -----------------------------
        # Load audio
        # -----------------------------
        y, sr = librosa.load(path, sr=16000, mono=True)

        if y is None or len(y) == 0:
            return {
                "label": "neutral",
                "intensity": 0.0
            }

        # Remove silence
        y, _ = librosa.effects.trim(y, top_db=20)

        if len(y) == 0:
            return {
                "label": "neutral",
                "intensity": 0.0
            }

        # -----------------------------
        # Feature Extraction
        # -----------------------------
        rms = float(np.mean(librosa.feature.rms(y=y)))
        zcr = float(np.mean(librosa.feature.zero_crossing_rate(y)))
        spectral_centroid = float(np.mean(
            librosa.feature.spectral_centroid(y=y, sr=sr)
        ))

        # Pitch
        f0, _, _ = librosa.pyin(
            y,
            fmin=librosa.note_to_hz("C2"),
            fmax=librosa.note_to_hz("C7")
        )

        valid_f0 = f0[~np.isnan(f0)]
        avg_pitch = float(np.mean(valid_f0)) if len(valid_f0) > 0 else 0.0

        # Tempo
        onset_env = librosa.onset.onset_strength(y=y, sr=sr)
        tempo, _ = librosa.beat.beat_track(
            onset_envelope=onset_env, sr=sr
        )
        tempo = float(np.atleast_1d(tempo)[0])

        # -----------------------------
        # Emotion Classification
        # -----------------------------
        if rms < 0.03 and avg_pitch < 180 and tempo < 95:
            label = "sad"

        elif rms > 0.055 and zcr > 0.08 and spectral_centroid > 1700:
            label = "angry"

        elif avg_pitch > 230 and tempo > 105:
            label = "excited"

        elif avg_pitch > 190 and spectral_centroid > 1500:
            label = "happy"

        else:
            label = "neutral"

        # -----------------------------
        # Intensity (scaled loudness)
        # -----------------------------
        intensity = round(min(1.0, rms * 10), 3)

        return {
            "label": label,
            "intensity": intensity
        }

    except Exception as e:
        print("Audio emotion error:", e)

        return {
            "label": "neutral",
            "intensity": 0.0
        }