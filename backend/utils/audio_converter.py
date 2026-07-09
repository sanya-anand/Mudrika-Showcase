from pydub import AudioSegment

def convert_to_wav_16k(input_path):
    audio = AudioSegment.from_file(input_path)  # mp4, webm, mp3, wav
    audio = audio.set_frame_rate(16000).set_channels(1)

    output_path = input_path.rsplit(".", 1)[0] + ".wav"
    audio.export(output_path, format="wav")

    return output_path
