from langchain_ollama import ChatOllama

ollama_llm = ChatOllama(
    model="deepseek-r1:1.5b",
    # base_url="http://localhost:8000",
)
message = [("user","翻译成英语：今天天气真好")]
resp= ollama_llm.invoke(message)
print(resp.content)