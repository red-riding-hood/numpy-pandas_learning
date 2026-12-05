from FlagEmbedding import BGEM3FlagModel

bgem3_client = BGEM3FlagModel(
    model_name_or_path=r"D:\BaiduNetdiskDownload\agent开发\尚硅谷AI全能开发260812线上同步\08_尚硅谷AI全能开发技术之LangChain3\2.资料\assets\models\bge-m3",
    return_dense=True, # 返回稠密向量，默认自动返回
    return_sparse=True # 返回稀疏向量，默认不返回
    )
resp = bgem3_client.encode("Hello, how are you?")

print(resp)

# 获取稠密向量表示
dense_vector = resp['dense_vecs']

# 获取稀疏向量表示
sparse_vector = bgem3_client.convert_id_to_token(
    resp['lexical_weights']
)

print("Dense Vector:", dense_vector)
print("Sparse Vector:", sparse_vector)