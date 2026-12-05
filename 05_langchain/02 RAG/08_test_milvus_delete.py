from pymilvus import MilvusClient

def get_milvus_client():
    return MilvusClient(uri= "http://192.168.10.150:19530",token="")

def delete_demo(client):
    # 删除集合
    res = client.delete(
        collection_name="demo_collection",
        filter="id in [470935581878524310, 470935581878524311]" # 删除 id 为 1、2、3 的数据
    )
    print(res)

if __name__ == "__main__":
    client = get_milvus_client()
    delete_demo(client)