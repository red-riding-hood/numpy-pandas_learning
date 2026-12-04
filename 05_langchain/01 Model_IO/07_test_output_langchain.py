from langchain_google_genai import ChatGoogleGenerativeAI


def json_output_use_langchain():
    import os

    from dotenv import load_dotenv
    from pydantic import BaseModel, Field

    from langchain_openai import ChatOpenAI

    ## 1.加载环境变量,初始化llm
    load_dotenv()
    llm = ChatGoogleGenerativeAI(
            model = "deepseek-flash",
            temperature = 0.0,
            api_key=os.getenv('OPENAI_API_KEY'),
            base_url="https://api.openai-proxy.org/google"
        )

    ## 定义一个pydantic模型，用于表示日历事件
    class CalendarEvent(BaseModel):
        name: str= Field(...,description="The name of the event")
        date: str= Field(...,description="The date of the event")
        participants: list[str] = Field(...,description="The participants of the event")

    # 3.使用with-structured-output，得到一个新llm，用于生成结构化输出
    new_llm = llm.with_structured_output(schema = CalendarEvent)

    # 4.调用新的llm，生成结构化输出
    res = new_llm.invoke("2026年5月13日，张三和李四要参加一场会议，会议名称为“genai”")
    print(res)
    print(type(res))

json_output_use_langchain()

