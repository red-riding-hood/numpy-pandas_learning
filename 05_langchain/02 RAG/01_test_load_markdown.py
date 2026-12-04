from typing import List

from langchain_community.document_loaders import UnstructuredMarkdownLoader
from langchain_core.documents import Document

def markdown_loader():
    # 构造加载器
    loader = UnstructuredMarkdownLoader(
        file_path=r"C:\Users\16384\Desktop\05 论文\1. 综合指数与榜单.md",
        encoding="utf-8",
        mode="elements",
    )

    docs :List[Document] = loader.load()
    return docs

for doc in docs:
    print(doc)
    print(doc.page_content)