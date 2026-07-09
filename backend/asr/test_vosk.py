import sys
from vosk_asr import transcribe_audio

if __name__ == "__main__":
    audio_file = sys.argv[1]
    print("Transcribing:", audio_file)
    print("\nText:", transcribe_audio(audio_file))
