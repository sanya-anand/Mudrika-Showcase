import soundfile as sf
import numpy as np
from vosk import Model, KaldiRecognizer
import json
import os
import librosa

MODEL_PATH = os.path.join(os.path.dirname(__file__), "model")

# Load model once
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError("Vosk model folder not found at: " + MODEL_PATH)

model = Model(MODEL_PATH)

import wave
import json
from vosk import KaldiRecognizer

def transcribe_with_vosk(wav_path):
    wf = wave.open(wav_path, "rb")

    if wf.getnchannels() != 1 or wf.getframerate() != 16000:
        raise ValueError("Audio must be mono 16kHz WAV")

    recognizer = KaldiRecognizer(model, wf.getframerate())
    recognizer.SetWords(True)

    while True:
        data = wf.readframes(4000)
        if len(data) == 0:
            break
        recognizer.AcceptWaveform(data)

    result = recognizer.FinalResult()
    print("ASR output:", result)

    return json.loads(result).get("text", "")


def transcribe_audio(audio_path):
    # Load and resample audio to 16kHz mono
    audio, sr = librosa.load(audio_path, sr=16000, mono=True)

    # Save temporary resampled file
    temp_path = os.path.join(os.path.dirname(audio_path), "temp_16k.wav")
    sf.write(temp_path, audio, 16000)

    # Run Vosk transcription
    return transcribe_with_vosk(temp_path)