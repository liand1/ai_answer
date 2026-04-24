import os
import dashscope
import pyaudio
import time
import base64
import numpy as np

dashscope.base_http_api_url = 'https://dashscope.aliyuncs.com/api/v1'
api_key='sk-159f7be346df4de1a129de91a58196ac'


def speak_text(text):
    p = pyaudio.PyAudio()
    # 创建音频流
    stream = p.open(format=pyaudio.paInt16,
                    channels=1,
                    rate=24000,
                    output=True)
    response = dashscope.MultiModalConversation.call(
        # 新加坡和北京地域的API Key不同。获取API Key：https://help.aliyun.com/zh/model-studio/get-api-key
        # 若没有配置环境变量，请用百炼API Key将下行替换为：api_key = "sk-xxx"
        api_key=api_key,
        # 如需使用指令控制功能，请将model替换为qwen3-tts-instruct-flash
        model="qwen3-tts-flash",
        text=text,
        voice="Cherry",
        language_type="Chinese",  # 建议与文本语种一致，以获得正确的发音和自然的语调。
        # 如需使用指令控制功能，请取消下方注释，并将model替换为qwen3-tts-instruct-flash
        # instructions='语速较快，带有明显的上扬语调，适合介绍时尚产品。',
        # optimize_instructions=True,
        stream=True
    )

    for chunk in response:
        if chunk.output is not None:
            audio = chunk.output.audio
            if audio.data is not None:
                wav_bytes = base64.b64decode(audio.data)
                audio_np = np.frombuffer(wav_bytes, dtype=np.int16)
                # 直接播放音频数据
                stream.write(audio_np.tobytes())
            if chunk.output.finish_reason == "stop":
                print("finish at: {} ", chunk.output.audio.expires_at)
    time.sleep(0.8)
    # 清理资源
    stream.stop_stream()
    stream.close()
    p.terminate()


if __name__ == "__main__":
    speak_text("李溜溜你是个小朋友。")
