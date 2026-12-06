from langchain.chat_models import init_chat_model
from langchain_tavily import TavilySearch
from langchain.agents import create_agent
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

# 1.定义模型
llm = init_chat_model(
    model= "deepseek-flash",
    api_key=os.environ["OPENAI_API_KEY"],
    base_url=os.environ["OPENAI_BASE_URL"],
)

# 2.创建tavily搜索工具对象
search = TavilySearch(max_results=5)
tools =[search]

# 3.创建agent
agent = create_agent(
    model = llm,
    tools=tools,
    system_prompt = "您是一个有搜索能力的助手，请根据用户问题进行搜索并返回结果"
)

# 4.调用agent
resp = agent.invoke(
    {
        "messages":[
            {"role":"user","content":"慕尼黑 2026-12-16天气如何？"}
        ]
    }
)

# print(resp)
print(resp["messages"][-1].content)

'''
    因为 resp 是一个字典，里面的 "messages" 保存了这次运行的消息列表，按发生顺序排列：
resp = {
    "messages": [
        HumanMessage(...),  # 用户的问题
        AIMessage(...),     # 模型请求调用搜索工具
        ToolMessage(...),   # 搜索工具返回的信息
        AIMessage(...),     # 模型最终回答
    ]
}
    只打印最后一条消息的正文，不会打印前面的过程
    
'''