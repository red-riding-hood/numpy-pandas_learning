
import os

from dotenv import load_dotenv
from langchain_core.output_parsers import JsonOutputParser
from langchain_openai import ChatOpenAI
from pydantic import BaseModel,Field
## 1.加载环境变量
load_dotenv()

# pydantic依赖库用于数据验证和设置默认值
class Prime(BaseModel):
    prime: list[int]=Field(description="素数")
    count: list[int]=Field(description="小于该素数的素数个数")

def json_output_parser():

    llm = ChatOpenAI(
        model = "deepseek-flash",
        temperature = 0.0,
        api_key=os.getenv('OPENAI_API_KEY'),
        base_url=os.getenv('OPENAI_BASE_URL')
    )

    parser = JsonOutputParser(pydantic_object=Prime)
    formatted_prompt = parser.get_format_instructions()

    resp = llm.invoke(
        [
            {"role":"system","content":formatted_prompt},
            {"role":"user","content":"输出五个1000-19999之间的素数，以及每个小于该素数的个数"}
        ]
    )

    print(resp.content)

json_output_parser()