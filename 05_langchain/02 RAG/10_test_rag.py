from pymilvus import MilvusClient
from test_milvus_search import hybrid_vector_search_example_rrf, get_milvus_client
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

def rag_demo(client:MilvusClient,query:str):
    from langchain_openai import ChatOpenAI
    # 1、使用 LangChain 的 ChatOpenAI 模型进行问答
    llm = ChatOpenAI(
    model="deepseek-flash",
    api_key=os.environ["OPENAI_API_KEY"],
    base_url=os.environ["OPENAI_BASE_URL"],
)
    retrieval_res = hybrid_vector_search_example_rrf(client,query)
    print(retrieval_res)

    # 构造上下文
    context = "\n".join([hit["entity"]["text"] for hit in retrieval_res[0]])
    message_list = [
        {"role": "system", "content": "你是一个专业的民法典法律顾问，请根据上下文回答问题，当上下文无法回答问题时，请回答‘根据上下文无法回答该问题’。"},
        {"role": "user", "content": f"根据以下上下文回答问题：{context}\n\n问题： {query}"}
    ]

    # 生成文本
    res =llm.invoke(message_list)
    print(res)

if __name__=="__main__":
    client = get_milvus_client()
    rag_demo(client,'父母对未成年子女是否具有抚养权')