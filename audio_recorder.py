import speech_recognition as sr


def record_audio(output_path="recorded_audio.wav", duration=6):
    """Record audio from the microphone for a fixed duration and save to WAV."""
    recognizer = sr.Recognizer()
    microphone = sr.Microphone()

    with microphone as source:
        recognizer.adjust_for_ambient_noise(source, duration=1)
        print(f"开始录音，持续 {duration} 秒。请说话。")
        audio = recognizer.record(source, duration=duration)

    data = audio.get_wav_data()
    with open(output_path, "wb") as f:
        f.write(data)

    print(f"音频录制完成，已保存: {output_path}")
    return output_path


if __name__ == "__main__":
    record_audio()
