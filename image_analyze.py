import os
from dashscope import MultiModalConversation
import dashscope 

# 各地域配置不同，请根据实际地域修改
dashscope.base_http_api_url = "https://dashscope.aliyuncs.com/api/v1"

def image_analysis(text, language="zh-CN"):

    # 将xxx/eagle.png替换为你本地图像的绝对路径
    local_path = "./capture.jpg"
    image_path = f"file://{local_path}"
    messages = [
                    {'role':'user',
                    'content': [{'image': image_path},
                                {'text': text}]}]
    response = MultiModalConversation.call(
        # 若没有配置环境变量，请用百炼API Key将下行替换为：api_key="sk-xxx"
        # 各地域的API Key不同。获取API Key：https://help.aliyun.com/zh/model-studio/get-api-key
        api_key='sk-159f7be346df4de1a129de91a58196ac',
        model='qwen3.6-flash',  # 此处以qwen3.6-flash为例，可按需更换模型名称。模型列表：https://help.aliyun.com/zh/model-studio/models
        messages=messages)
    print(response.output.choices[0].message.content[0]["text"])
    return response.output.choices[0].message.content[0]["text"]


if __name__ == "__main__":
    text = "图中有一块白板，白板上面有小朋友做的练习题，有数学，拼音和汉字, 我们只分析数学题做的对不对，"
    "如果数学题目对的话，直接夸一下这个马上要6岁的小男孩， 如果不对则给它错误的题目进"
    "行分析，告诉他哪里错了，并且鼓励他继续努力。回答要简单明了，适合小朋友听懂的语言。 如果白板上没有"
    "数学题，则直接回复'白板上没有数学题'。如果白板上有数学题但没有做，则回复'白板上有数学题，但没有做'。"
    "如果图中没有白板，则回复'图中没有白板，请先把摄像头正对白板'。 强调：回答要简洁明了，不用解释过多细节，适合小朋友听懂的语言。" 
    image_analysis(text)    