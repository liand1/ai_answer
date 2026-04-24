from image_analyze import image_analysis
from wake_word_detector import listen_for_wake_word
from camera_capture import capture_image
from audio_recorder import record_audio
from speech_to_text import transcribe_audio
from text_to_speech import speak_text


def main():
    print("=== 问题助手已启动 ===")
    print("说“奥特曼”唤醒设备，然后开始录音。")

    while True:
        try:
            listen_for_wake_word()
            photo_path = capture_image(output_path="capture.jpg")
            audio_path = record_audio(output_path="recorded_audio.wav", duration=6)
            user_text = transcribe_audio(audio_path)

            print(f"识别到的文字: {user_text}")
            print(f"照片已保存: {photo_path}")

            if not user_text:
                speak_text("我没有听清楚，请再说一遍。")
                continue

            # 在这里把 user_text 和 photo_path 交给大模型分析。
            # 例如调用模型 API，将图片和文字一并发送。

            answer = image_analysis(get_text())
            print(answer)
            speak_text(answer)

        except KeyboardInterrupt:
            print("已退出。")
            break
        except Exception as exc:
            print(f"发生错误: {exc}")
            speak_text("发生错误，请检查设备和网络后重试。")

def get_text():
    return "图中有一块白板，白板上面有小朋友做的练习题，有数学，拼音和汉字, 我们只分析数学题做的对不对，"
    "如果数学题目对的话，就把题目都念一遍，然后夸一下这个马上要6岁的小男孩， 如果不对则给它错误的题目进"
    "行分析，告诉他哪里错了，并且鼓励他继续努力。回答要简单明了，适合小朋友听懂的语言。 如果白板上没有"
    "数学题，则直接回复'白板上没有数学题'。如果白板上有数学题但没有做，则回复'白板上有数学题，但没有做'。"
    "如果图中没有白板，则回复'图中没有白板，请先把摄像头正对白板'。 强调：回答要简洁明了，不用解释过多细节，适合小朋友听懂的语言。" 

if __name__ == "__main__":
    main()
