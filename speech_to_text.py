import speech_recognition as sr


def transcribe_audio(audio_path, language="zh-CN"):
    """Convert a WAV audio file to text using Google Speech Recognition."""
    recognizer = sr.Recognizer()
    with sr.AudioFile(audio_path) as source:
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio, language=language)
        return text
    except sr.UnknownValueError:
        return ""
    except sr.RequestError as exc:
        raise RuntimeError(f"语音识别服务错误: {exc}")


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 2:
        print("用法: python speech_to_text.py <audio_path>")
    else:
        result = transcribe_audio(sys.argv[1])
        print(f"转写结果: {result}")
