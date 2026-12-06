# pip install langchain_mcp_adapters
# pip install --upgrade mcp langchain-mcp-adapters
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import InMemorySaver
import asyncio
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[2] / ".env")


client = MultiServerMCPClient(
    {
        "12306-mcp": {
            "transport": "streamable_http",
            "url": "https://mcp.api-inference.modelscope.net/de7fab95467543/mcp"
        },
        
        # "amap-maps": {
        # "transport": "streamable_http",
        # "url": "https://mcp.api-inference.modelscope.net/14db9c03451e47/mcp"
        # }
    }
)

def print_message(message):
    from langchain.messages import AIMessage,HumanMessage,ToolMessage
    if isinstance(message,AIMessage):
        print("AI 回复：",message.content)
        print("AI 决定调用工具",message.tool_calls)
    elif isinstance(message,HumanMessage):
        print("用户输入：",message.content)
    elif isinstance(message,ToolMessage):
        print("工具调用：",message.content)
    else:
        print("未知消息类型")

async def main():
    tools = await client.get_tools()
    print(tools)
    
    def handle_tool_error(error) -> str:
        return f"Tool execution failed: {str(error)}"

    # 配置工具错误所对应的处理方式，避免工具调用错误导致整个 agent执行过程退出
    for tool in tools:
        tool.handle_tool_error = handle_tool_error

    llm = ChatOpenAI(
        model="deepseek-flash",
        api_key=os.environ["OPENAI_API_KEY"],
        base_url=os.environ["OPENAI_BASE_URL"],
    )
    
    agent = create_agent(
        llm,
        tools,
    )
    while True:
        user_input = input(">")
        if user_input == "exit":
            break

        res = await agent.ainvoke({"messages": [{"role": "user","content": user_input}]},config={"configurable":{"thread_id":"1"}})
        print(res['messages'][-1].content,end="\n\n")
        for message in res["messages"]:
            print_message(message)
            print("\n")
        print("\n")
                                                 
asyncio.run(main())