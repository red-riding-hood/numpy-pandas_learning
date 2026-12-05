'''
    演示文档切割：递归字符切割器

    RecursiveCharacterTextSplitter 是 LangChain 中的一个文本切割器，用于将长文本递归地切割成较小的片段。它通过指定的分隔符（如换行符、句号、空格等）来进行切割，确保每个片段的长度不超过指定的最大长度，同时尽量保持语义完整性。

'''
from langchain_community.document_loaders import UnstructuredPDFLoader, UnstructuredWordDocumentLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# 1.加载文档
doc= UnstructuredWordDocumentLoader(r"C:\Users\16384\Desktop\04 genai\Project Proposal.docx",mode="single",encoding="utf-8").load()

# 2.使用 RecursiveCharacterTextSplitter 切割器进行切割
docs=RecursiveCharacterTextSplitter(
    chunk_size=1000,  # 每个片段的最大长度
    chunk_overlap=50,  # 片段之间的重叠长度
    length_function=len,  # 用于计算文本长度的函数
    add_start_index=True,  # 是否在每个片段中添加起始索引   
    separators=["\n\n", "\n", ".", "!", "?", ",", " ", ""],  # 切割的分隔符列表
).split_documents(doc)

# 3.打印切割后的片段
for doc in docs:
    print(doc.page_content)
    print("====================================")