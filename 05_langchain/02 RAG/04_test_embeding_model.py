'''

    将加载文档切片并向量化
    即：生成1024维度的浮点型列表

'''
from langchain_huggingface import HuggingFaceEmbeddings

# 1.创建嵌入模型客户端
model_client = HuggingFaceEmbeddings(model_name=r"D:\BaiduNetdiskDownload\agent开发\尚硅谷AI全能开发260812线上同步\08_尚硅谷AI全能开发技术之LangChain3\2.资料\assets\models\bge-m3")

# 2.使用嵌入模型客户端生成向量表示
result = model_client.embed_query("万用表怎么测电阻")

print(result)
print(type(result))

