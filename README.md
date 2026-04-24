# AI 问题助手

## 说明

该项目实现了一个简单的 Python 语音唤醒 + 录音转文字 + 摄像头拍照的原型。各功能拆分到不同文件：

- `wake_word_detector.py`：监听唤醒词“奥特曼”。
- `audio_recorder.py`：录制麦克风音频并保存为 WAV。
- `speech_to_text.py`：将录音转换为文字。
- `camera_capture.py`：拍摄一张照片并保存。
- `text_to_speech.py`：将回复通过扬声器播放出来。
- `main.py`：整合唤醒、拍照、录音、转写和播放。

## 安装

建议使用虚拟环境：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

> Windows 下 `PyAudio` 安装可能需要先安装对应的 wheel。若安装失败，可尝试从 `https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio` 下载。

## 运行

```powershell
python main.py
```

## 后续扩展

你可以在 `main.py` 中将 `photo_path` 和 `user_text` 发送给大模型接口，让模型分析题目并生成答案。