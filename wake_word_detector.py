import speech_recognition as sr


def listen_for_wake_word(wake_word="奥特曼", timeout=None, phrase_time_limit=5):
    """Listen on the microphone until the wake word is heard."""
    recognizer = sr.Recognizer()
    microphone = sr.Microphone()

    with microphone as source:
        recognizer.adjust_for_ambient_noise(source, duration=1)
        print(f"正在监听唤醒词，请说“{wake_word}”。")

    while True:
        with microphone as source:
            print("等待唤醒词... 持续说话后请保持安静。")
            audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)

        try:
            text = recognizer.recognize_google(audio, language="zh-CN")
            print(f"识别到语音: {text}")
            if wake_word in text:
                print("唤醒词已触发。")
                return text
        except sr.UnknownValueError:
            print("未识别到有效语音，继续监听。")
        except sr.RequestError as exc:
            raise RuntimeError(f"语音识别服务错误: {exc}")


if __name__ == "__main__":
    listen_for_wake_word()
