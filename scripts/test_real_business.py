'''
Descripttion: 
Author: huchendong
Date: 2026-06-29 15:01:19
LastEditors: huchendong
LastEditTime: 2026-06-29 16:42:44
'''
import pymongo
import requests
import json
from datetime import datetime


# ==========================================
# 1. 配置区（请根据你的实际接口修改这里！）
# ==========================================
# 你的 MongoDB 连接字符串


# 注意：用标准格式，不加 srv，但必须加 ssl=true 和 authSource=admin
MONGO_URI = (
    "mongodb://dbsupport_tiny:LJFRXlBnD57l389G@"
    "appxydb-shard-00-00-jb3bl.mongodb.net:27017,"
    "appxydb-shard-00-01-jb3bl.mongodb.net:27017,"
    "appxydb-shard-00-02-jb3bl.mongodb.net:27017/"
    "admin?authSource=admin&replicaSet=appxydb-shard-0&ssl=true"
)

API_URL = "HTTP://"
API_METHOD = "POST"
API_PAYLOAD = {  # 如果不需要请求体就留空 {}
    "user_id": 10086,
    "product_name": "Python 自动化测试实战",
    "quantity": 1

}

# 数据库校验配置（接口操作的是哪个 MongoDB 集合？）
DB_NAME = "parsedb-tinyinvoice"   # 替换成你看到的业务库名
COLLECTION_NAME = "orders"        # 替换成你要查的集合名（比如 orders）
QUERY_FIELD = "user_id"           # 根据哪个字段去查？（比如 user_id）

# ==========================================
# 2. 执行核心测试逻辑
# ==========================================

print("1.连接 MongoDB...")# 注意：用标准格式，不加 srv，但必须加 ssl=true 和 authSource=admin
client = pymongo.MongoClient(MONGO_URI,ssl=True,tlsAllowInvalidCertificates = True)
db = client[DB_NAME]
collection = db[COLLECTION_NAME]
print("MongoDB 连接成功")


print("2. 调用业务接口")
if API_METHOD.upper() == "POST":
    resp = requests.post(API_URL, json=API_PAYLOAD)
else:
    resp = requests.get(API_URL, params=API_PAYLOAD)

print(f"接口状态码：{resp.status_code}")
assert resp.status_code == 200, f"接口调用失败！ 状态码：{resp.status_code}"
print("接口返回 200 OK")


api_result = resp.json()
print(f"接口返回数据：{api_result}")

# 提取接口返回的唯一标识（比如 ID），用来去数据库查
# 假设你的接口返回了 {"code": 0, "data": {"order_id": "12345"}}
# 这里根据你实际接口的结构来取，如果直接返回的就是 id，就用 api_result 本身
record_id = api_result.get("data",{}).get("order_id")
if not record_id:
    # 如果接口没返回 ID，我们就用请求参数里的 user_id 去查
    record_id = API_PAYLOAD.get("user_id")
print(f"使用查询条件：{QUERY_FIELD} = {record_id}")
print("3. 去mongodb 查询数据库数据。。。")
# 构建查询条件
db_query = {QUERY_FIELD:record_id}
db_result = collection.find_one(db_query)

# ==========================================
# 3. 法官判案（核心断言）
# ==========================================

assert db_result is not None, f"数据库里找不到{QUERY_FIELD}={record_id} 的记录！"
print(f"在mongodb 中找到记录:{db_result}")

# 验证关键字段是否一致（比如价格、状态）
# 这里根据你的业务来断言，比如检查状态是否变成了 "created"
assert db_result.get("status") == "created",f"状态不对！预期'created',实际{db_result.get('status')}"

print("全部校验通过！接口功能正常过，数据已正确落库")

print("🎉 全部校验通过！接口功能正常，数据已正确落库！")

# ==========================================
# 4. （可选）清理/记录
# ==========================================
print(f"🧹 测试完成，当前查询记录 ID: {db_result.get('_id')}")
client.close()


