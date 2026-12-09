'''
    图的执行
        流式输出：每个节点执行完，就可以打印节点结果
        非流式：所有节点执行完，才能查看节点结果

        查看历史

'''
import operator
from typing import Annotated, List, TypedDict

from langgraph.graph import END, START, StateGraph

# 1.定义图状态
class State(TypedDict):
    aggregate:Annotated[List[str],operator.add]  # 聚合每个节点返回的集合（累加）


# 2.定义节点
def a(state:State)->dict[str,str]:
    print("Adding 'A' to []")
    return{
        "aggregate":['A']
    }

def b(state:State)->dict[str,str]:# 是类型标注，和js不一样，
    print("Adding 'B' to []")
    return{
        "aggregate":['B']
    }

def c(state:State)->dict[str,str]:
    print("Adding 'C' to []")
    return{
        "aggregate":['C']
    }

def b2(state:State)->dict[str,str]:
    print("Adding 'B_2' to []")
    return{
        "aggregate":['B_2']
    }

def d(state:State)->dict[str,str]:
    print("Adding 'D' to []")
    return{
        "aggregate":['D']
    }

# 3.创建图对象
def build_graph():
    graph = StateGraph(State)

    #4.添加节点
    graph.add_node(a)
    graph.add_node(b)
    graph.add_node(c)
    graph.add_node(b2)
    graph.add_node(d)

    # 5.添加边
    graph.add_edge(START,"a")
    graph.add_edge("a","b")
    graph.add_edge("b","b2")
    graph.add_edge("b2","d")
    graph.add_edge("a","c")
    graph.add_edge("c","d")
    # 当前版本为两节点分别执行，d执行两次
    # graph.add_edge(["b2","c"],"d") 两个边都执行完才能执行d
    graph.add_edge("d",END)

    return graph

def main():
    # 6.编译图
    graph = build_graph()
    compiled_graph = graph.compile()

    # 7.执行图
    state = {"aggregate":[]}
    final_state = compiled_graph.invoke(state) #非流量
    # compiled_graph.stream() #流式

    #8.解析结果
    print("最终形态",final_state)

    #9.打印流程图
    compiled_graph.get_graph().print_ascii()

if __name__ =="__main__":
    main()

'''
最终形态 {'aggregate': ['A', 'B', 'C', 'B_2', 'D', 'D']}
  +-----------+   
  | __start__ |   
  +-----------+   
        *         
        *         
        *         
      +---+       
      | a |       
      +---+       
     *     *      
     *      *     
    *        *    
+---+         *   
| b |         *   
+---+         *   
   *          *   
   *          *   
   *          *   
+----+     +---+  
| b2 |     | c |  
+----+     +---+  
      *    *      
      *   *       
       * *        
      +---+       
      | d |       
      +---+       
        *         
        *         
        *         
   +---------+    
   | __end__ |    
   +---------+  

'''
