'''
    测试提示词模板
        提示词：没有参数
        提示词模板：有参数
'''
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_deepseek import ChatDeepSeek

def prompt_template():
    # 1.定义提示词模板
    template = ChatPromptTemplate.from_messages(
        messages = [
            ("system", "您是一名数码产品专家。"),
            (
                "user",
                "请评论{product}，分别从{aspect1}和{aspect2}两个方面进行评价。",
            )
        ]
    )

    # 2.给模板传递参数，生成提示词
    messages= template.invoke({"product":"iphone16 pro","aspect1":"性能","aspect2":"外观"})

    # 3.创建LLM客户端
    llm = ChatDeepSeek(model="deepseek-flash",temperature=0.0)
    # 4.调用LLM
    res = llm.invoke(messages)
    # 5.结果处理
    print(res)

prompt_template()