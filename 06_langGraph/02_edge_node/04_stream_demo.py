# 04_nodes/08_stream_demo.py

import os
import time
from typing import TypedDict, Annotated, List
import operator

from langchain.chat_models import init_chat_model
from langchain_core.messages import BaseMessage, HumanMessage
from langgraph.graph import StateGraph, START, END
from langgraph.runtime import Runtime


# 初始化 LLM
llm_client = init_chat_model(
    model="deepseek-flash",
    model_provider="openai",
    base_url=os.getenv("OPENAI_BASE_URL"),
    api_key=os.getenv("OPENAI_API_KEY"),
)


# 1. 定义图状态
class State(TypedDict):
    input: str
    messages: Annotated[List[BaseMessage], operator.add]
    current_step: str


# 2. 定义节点
def node_input(state: State):
    """接收用户输入"""
    input = state["input"]
    return {
        "messages": [HumanMessage(content=input)],
        "current_step": "接收用户输入"
    }

# 3. 定义节点
def node_processing(state: State, runtime: Runtime):
    """
    模拟中间处理过程，并使用 writer 输出自定义流式数据
    这对应 stream_mode="custom"
    """
    steps = ["正在分析意图...", "正在检索知识库...", "正在构建Prompt..."]
    writer = runtime.stream_writer

    for i, step in enumerate(steps):
        time.sleep(0.5)  # 模拟耗时操作

        # 使用 writer 发送自定义数据 (不影响图的状态)
        # 这些数据只能通过 stream_mode="custom" 接收到
        writer({
            "step_index": i + 1,
            "description": step,
            "timestamp": time.time()
        })

    return {"current_step": "处理完成"}

# 4. 定义节点
def node_generation(state: State):
    """
    LLM 生成答案
    LangGraph 的 stream_mode="messages" 会自动捕获 LLM 的流式输出
    """
    # 调用 LLM
    response = llm_client.invoke(state["messages"])

    return {
        "messages": [response],
        "current_step": "生成完成"
    }


# 5. 构建图
def build_graph():

    graph = StateGraph(State)
    graph.add_node("input", node_input)
    graph.add_node("process", node_processing)
    graph.add_node("generate", node_generation)

    graph.add_edge(START, "input")
    graph.add_edge("input", "process")
    graph.add_edge("process", "generate")
    graph.add_edge("generate", END)

    return graph.compile()


# 4. 演示不同的流式输出模式
def demo_langgraph():

    initial_state = {"input": "你是谁", "messages": [], "current_step": "start"}
    app = build_graph()

    # 1. Mode: values (输出完整状态)
    print(f"\n{'=' * 20} 1. Mode: values {'=' * 20}") # 执行stream的values
    print("描述: 每执行完一个节点，输出当前的完整 State")
    for event in app.stream(initial_state, stream_mode="values"):
        # print(f"State: keys={list(event.keys())}, step={event.get('current_step')}")
        print(f"State: {event}")

    # 2. Mode: updates (输出增量更新)
    print(f"\n{'=' * 20} 2. Mode: updates {'=' * 20}")
    print("描述: 每执行完一个节点，输出该节点返回的增量数据")
    for event in app.stream(initial_state, stream_mode="updates"):
        print(f"Update: {event}")

    # 3. Mode: custom (输出自定义数据)
    print(f"\n{'=' * 20} 3. Mode: custom {'=' * 20}")
    print("描述: 仅输出节点内部通过 writer() 发送的数据")
    for event in app.stream(initial_state, stream_mode="custom"):
        print(f"Custom Data: {event}")

    # 4. Mode: messages (输出 LLM Token)
    print(f"\n{'=' * 20} 4. Mode: messages {'=' * 20}")
    print("描述: 输出 LLM 生成的消息片段 (Token)")
    for chunk, metadata in app.stream(initial_state, stream_mode="messages"):
        node_name = metadata.get('langgraph_node', 'unknown')
        # 打印 Token 内容，模拟打字机效果
        print(f"[{node_name}] Token: {chunk.content!r}")
        time.sleep(0.1)  # 仅用于演示视觉效果

    # 5. Mode: debug (调试模式)
    print(f"\n{'=' * 20} 5. Mode: debug {'=' * 20}")
    print("描述: 输出所有详细的执行信息")
    count = 0
    for event in app.stream(initial_state, stream_mode="debug"):
        if count < 3:  # 仅演示前几条
            print(f"Debug Event: {event['type']} - {event.get('payload', {}).get('name')}")
        count += 1
    print("... (省略后续 debug 信息)")

    # 6. Mixed Mode (混合模式)
    print(f"\n{'=' * 20} 6. Mixed Mode {'=' * 20}")
    print("描述: 同时获取 updates 和 custom 数据")
    for mode, data in app.stream(initial_state, stream_mode=["updates", "custom"]):
        if mode == "updates":
            print(f"[Updates] 来自节点 {list(data.keys())[0]}")
        elif mode == "custom":
            print(f"[Custom] {data['description']}")


if __name__ == "__main__":
    demo_langgraph()