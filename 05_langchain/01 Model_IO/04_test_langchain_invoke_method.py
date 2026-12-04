import os

import asyncio
from time import sleep

from dotenv import load_dotenv
from langchain_classic.chat_models import init_chat_model
from langchain_core.messages import HumanMessage

'''
    调用大模型方式
        1.invoke（）同步调用
        2.ainvoke（）异步调用
        3.stream（）流式调用
        batch（）批量调用
'''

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
## 3.1 同步调用
# resp = client.invoke("你是谁")

## 3.2 异步调用
# async def testAsync():
#     resp= await client.ainvoke("你是谁")
#     print(resp.content)
#
# asyncio.run(testAsync()) # 用事件循环管理协程函数

## 3.3 流式调用
resp = client.stream("你是谁")
for chunk in resp:
    print(chunk.content,end= " ")

## 3.4 批量调用
resp = client.batch(
    inputs=[
        [HumanMessage("什么是langchain")],
        [HumanMessage("什么是RAG")]
    ]
)

for chunk in resp:
    print(chunk.content)


## 4.处理结果
# print(resp.content)