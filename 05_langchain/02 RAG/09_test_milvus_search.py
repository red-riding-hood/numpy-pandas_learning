from pymilvus import MilvusClient
from FlagEmbedding import BGEM3FlagModel
from typing import Dict, Tuple, List

def get_milvus_client(uri= "http://192.168.10.150:19530",token=""):
    # 1.创建Milvus客户端
    return MilvusClient(uri=uri,token=token)

def get_bge_m3_model(model_path=r"D:\BaiduNetdiskDownload\agent开发\尚硅谷AI全能开发260812线上同步\08_尚硅谷AI全能开发技术之LangChain3\2.资料\assets\models\bge-m3"):
    # 2.创建BGEM3客户端
    return BGEM3FlagModel(
        model_name_or_path=model_path,
        return_dense=True, # 返回稠密向量，默认自动返回
        return_sparse=True # 返回稀疏向量，默认不返回
    )

    # 工具方法：
def encode_query(model:BGEM3FlagModel, query:str) ->  Tuple[List[float], Dict[str, float]]:
    # 3.编码查询文本
    embedding_result = model.encode([query], return_dense=True, return_sparse=True)
    dense_vecs = embedding_result['dense_vecs'][0]
    sparse_vecs = embedding_result['lexical_weights'][0]
    return dense_vecs, sparse_vecs

def print_hits(title:str, hits:List[Dict]):
    print(f"=== {title} ===")
    for i,hit in enumerate(hits, start=1):
        entity = hit.get('entity', {})
        print(
            {
                "rank": i,
                "id": entity.get('id'),
                "distance": hit.get('distance'),
                "metadata": entity.get('metadata'),
                "text": entity.get('text')
            }
        )

def dense_vector_search_example(client:MilvusClient,query:str,limit:int=5):
    # 稠密向量搜索实例： 相似度查找  cosine  L2(打分) ；HNSW（索引）
    model = get_bge_m3_model()
    dense_vecs,_ = encode_query(model,query)
    result = client.search(
        collection_name="demo_collection", # 集合名称
        data=[dense_vecs], # 查询向量
        anns_field="dense_vector", # 稠密向量字段名称
        search_params={"metric_type":"cosine"}, # 相似度度量类型
        limit=limit, # 返回的结果数量
        output_fields=["id","metadata","text"], # 输出字段

    )
    print_hits("Dense Vector Search Results", result[0])
    return result

def sparse_vector_search_example(client:MilvusClient,query:str,limit:int=5):
    # 稀疏向量搜索实例： 相似度查找  IP(打分) ；SPARSE_INVERTED_INDEX（倒排索引）
    model = get_bge_m3_model()
    sparse_vecs, _=encode_query(model,query)
    result = client.search(
        collection_name="demo_collection", # 集合名称
        data=[sparse_vecs], # 查询向量
        anns_field="sparse_vector", # 稀疏向量字段名称
        search_params={"metric_type":"IP"}, # 相似度度量类型
        limit=limit, # 返回的结果数量
        output_fields=["id","metadata","text"], # 输出字段

    )
    print_hits("Sparse Vector Search Results", result[0])
    return result

def hybrid_vector_search_example_rrf(client:MilvusClient,query:str,limit:int=5):
    # 混合向量搜索实例：稠密向量 + 稀疏向量  RRF（Reciprocal Rank Fusion）融合算法
    from pymilvus import AnnSearchRequest, RRFRanker
    model = get_bge_m3_model()
    dense_vec, sparse_vec = encode_query(model,query)
    dense_req = AnnSearchRequest(
        data=[dense_vec],
        anns_field="dense_vector",
        param={"metric_type":"L2"},
        limit=limit,
    )
    sparse_req = AnnSearchRequest(
        data=[sparse_vec],
        anns_field="sparse_vector",
        param={"metric_type":"IP"},
        limit=limit,
    )
    result = client.hybrid_search(
        collection_name="demo_collection",
        reqs =[dense_req, sparse_req],
        ranker =RRFRanker(k=60),
        limit=limit,
        output_fields=["id","metadata","text"],
    )
    print_hits("Hybrid Vector Search Results (RRF)", result[0])
    return result

# =============================================================
def scaler_query_example(client:MilvusClient,query:str,limit:int=5):
    # 标量查询实例：基于元数据的过滤查询
    result = client.query(
        collection_name="demo_collection",
        filter=f"text like '%{query}%'",
        output_fields=["id","metadata","text"],
    )
    print_hits("标量查询结果", result)
    return result


if __name__ == "__main__":
    # hybrid_vector_search_example_rrf(get_milvus_client(), "受托人造成委托人损失")
    scaler_query_example(get_milvus_client(), "受托人造成委托人损失")