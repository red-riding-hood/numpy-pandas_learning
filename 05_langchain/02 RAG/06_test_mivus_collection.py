from pymilvus import DataType, MilvusClient

# 1.创建Milvus客户端
def get_milvus_client():
    client = MilvusClient(
        uri= "http://192.168.10.150:19530",#不写就默认本地
        token= "", #不写就默认空
        )
    return client

def build_schema(client:MilvusClient):

    # 2.创建集合模式(schema)
    return(client.create_schema(
        auto_id=True, # 是否自动生成ID，默认True
    ).add_field(
        field_name="id",datatype=DataType.INT64, is_primary=True, auto_id=True
        ).add_field(
            field_name="dense_vector", datatype=DataType.FLOAT_VECTOR, dim=1024
            ).add_field(
            field_name="sparse_vector", datatype=DataType.SPARSE_FLOAT_VECTOR
            ).add_field(
            field_name="metadata", datatype=DataType.JSON
            ).add_field(
            field_name="text", datatype=DataType.VARCHAR, max_length=65535
            )
    )

def build_index(client:MilvusClient):
    # 3.给稠密向量和稀疏向量创建索引
    index_params = client.prepare_index_params()
    
    index_params.add_index(
        field_name="dense_vector",
        index_type="HNSW", # 索引类型（分层导航小世界图）
        metric_type="L2", # 相似度度量类型（欧氏距离/cosine夹角越小越相似）
    )
    
    index_params.add_index(
        field_name="sparse_vector",
        index_type="SPARSE_INVERTED_INDEX", # 倒排索引类型
        metric_type="IP", # 相似度度量类型（IP:内积+距离，距离越大越相似，夹角越小越相似）负无穷到正无穷
    )
    return index_params

def create_collection(client:MilvusClient):
    # 4.创建集合
    if not client.has_collection("demo_collection"):
        client.create_collection(
            collection_name="demo_collection",
            schema=build_schema(client),
            index_params=build_index(client)
        )
        list = client.list_collections()
        print(list)

create_collection(get_milvus_client())