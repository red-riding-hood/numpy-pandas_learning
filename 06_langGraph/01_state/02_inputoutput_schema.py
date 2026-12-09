# 目标：通过问题搜索答案
from typing import TypedDict
from langgraph.graph import END, START, StateGraph

         
# 1. 定义图状态
class MyState(TypedDict):
    query:str=None   # 输入问题
    rag_result:str = None #RAG检索结果——从Milvus数据库重检索文档
    web_search_result:str = None  #web检索结果
    final_result:str = None  #将两路检索结果进行合并：rag_result+websearchresult

class InputState(TypedDict):
    query:str = None

class OutputState(TypedDict):
    final_result:str = None

# 2. 定义节点函数
def rag_node(state:InputState)->MyState | dict: #这里只能取到一个值
    query = state['query']
    rag_result = f"RAG检索结果：{query}从Milvus检索一些数据"# 从Milvus检索一些数据
    # state['rag_result'] = rag_result
    # return state   # 方法1：返回全量数据，即完整对象，多节点并行不允许
    return {"rag_result":rag_result} #方法2：只返回增量数据，属于mystate对象子集

def web_search_node(state: InputState)->MyState | dict:
    query = state['query']
    web_search_result = f"WEB检索结果：{query},从WEB检索一些数据"# 从WEB检索一些数据
    return {"web_search_result":web_search_result} #方法2：只返回增量数据，属于mystate对象子集

def final_answer_node(state:MyState)->OutputState:
    rag_result = state['rag_result']
    web_search_result = state['web_search_result']
    final_result = f"最终结果：{rag_result}+{web_search_result}"
    return {"final_result":final_result} #方法2：只返回增量数据，属于mystate对象子集

# 3. 通过状态创建图实例
graph = StateGraph(
    state_schema= MyState,
    input_schema= InputState,
    output_schema= OutputState
    )

# 4. 添加节点
graph.add_node(rag_node)
graph.add_node(web_search_node)
graph.add_node(final_answer_node)

# 5. 添加边
graph.add_edge(START,"rag_node")
graph.add_edge(START,"web_search_node")
graph.add_edge("rag_node","final_answer_node")
graph.add_edge("web_search_node","final_answer_node")
graph.add_edge("final_answer_node",END)

# 6. 编译图
compiled_graph = graph.compile()

# 7. 启动工作流
state = {"query":"万用表怎么用"}
final_state = compiled_graph.invoke(state)

# 8. 输出结果
final_result = final_state['final_result']
print(final_result)

# compiled_graph.get_graph().print_ascii()