import os

from dotenv import load_dotenv
from langchain_classic.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, SystemMessage

## 1.加载环境变量
load_dotenv()

## 2.创建客户端
client = init_chat_model(
    model='deepseek-flash',
    model_provider='deepseek',
    api_key=os.getenv('OPENAI_API_KEY'),
    base_url=os.getenv('OPENAI_BASE_URL')
)
## 3.调用LLM
## 3.1 简单调用
# resp = client.invoke("你是谁")

## 3.2 参数为字典

## 3.3 参数为列表
## 3.3.1 列表为消息对象
# resp = client.invoke(
#     [
#         SystemMessage(content='你是一个天气预报专家'),
#         HumanMessage(content='今天山西省太原市天气如何')
#     ]
# )
## 3.3.2 列表为字典
# resp = client.invoke(
#     [
#         {"role":"system","content":"你是一个聊天助手"},
#         {"role":"user","content":"苹果是什么颜色"}
#     ]
# )
## 3.3.3 列表为元组
resp= client.invoke(
    [
        ("system", "你是一个聊天助手"),
        ("user", "苹果是什么颜色")
    ]
)

## 4.处理结果
print(type(resp))
print(resp.content)