from langchain.tools import tool
from langchain_core.messages import HumanMessage,ToolMessage
import logging
import os
from pathlib import Path
from dotenv import load_dotenv
#logging.basicConfig(level=logging.DEBUG)
load_dotenv(Path(__file__).resolve().parents[2] / ".env")

# 可选：通过BaseModel详细定义工具的参数
# from pydantic import BaseModel,Field
# class GetWeatherArgs(BaseModel):
#     city: str = Field(description="城市名称")
#     date: str = Field(description="日期，格式为 YYYY-MM-DD")
    
@tool
def get_weather(city, date) -> str:
    """获取指定城市在指定日期的天气"""
    return f"{city} 在 {date} 天气多云，有下雨的可能性"

from langchain_openai import ChatOpenAI
llm = ChatOpenAI(
    model="deepseek-flash",
    api_key=os.environ["OPENAI_API_KEY"],
    base_url=os.environ["OPENAI_BASE_URL"],
)
llm = llm.bind_tools([get_weather]) #注意，必须重新赋值

message_list = [
	HumanMessage(content="北京 2026-12-06 的天气")
]
res = llm.invoke(message_list)
message_list.append(res)

# 当前结果当中包含调用工具的出参
print('LLM 的首次回复：',res)

# 解析调用工具的出参，手动调用工具
tool_call = res.tool_calls[0]
args = tool_call['args']

# pip install langchain-tavily
import os
call_tool_res = get_weather.invoke(args)
id = tool_call['id']

#构造 Message 对象
tool_message = ToolMessage(tool_call_id=id,content=call_tool_res)
message_list.append(tool_message)
res = llm.invoke(message_list)
print('基于工具调用返回信息后，LLM 的回复：',res)