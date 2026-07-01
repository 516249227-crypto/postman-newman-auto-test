# # import pymongo

# # # 粘贴你从 Robo 3T 复制的完整 URI（注意密码要填真实值）
# # MONGO_URI = "mongodb://dbsupport_tiny:LJFRXlBnD57l389G@appxydb-shard-00-00-jb3bl.mongodb.net:27017,appxydb-shard-00-01-jb3bl.mongodb.net:27017,appxydb-shard-00-02-jb3bl.mongodb.net:27017/admin?replicaSet=appxydb-shard-0"

# # print("🔌 正在尝试连接真实的 MongoDB Atlas 集群...")

# # try:
# #     client = pymongo.MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
# #     client.admin.command('ping')
# #     print("✅ 连接成功！")
# #     print("📋 数据库列表：", client.list_database_names())
# #     client.close()
# # except Exception as e:
# #     print(f"❌ 报错：{e}")


# import pymongo

# # 使用 SRV 格式（自动处理 TLS 和副本集发现）
# MONGO_URI = "mongodb+srv://dbsupport_tiny:LJFRXlBnD57l389G@appxydb-shard-00-00-jb3bl.mongodb.net/admin?authSource=admin"

# print("🔌 正在通过 SRV 连接 MongoDB Atlas...")

# try:
#     client = pymongo.MongoClient(MONGO_URI, serverSelectionTimeoutMS=10000)
#     client.admin.command('ping')
#     print("✅ 连接成功！")
#     print("📋 数据库列表：", client.list_database_names())
#     client.close()
# except Exception as e:
#     print(f"❌ 报错：{e}")


import pymongo

# 注意：用标准格式，不加 srv，但必须加 ssl=true 和 authSource=admin
MONGO_URI = (
    "mongodb://dbsupport_tiny:LJFRXlBnD57l389G@"
    "appxydb-shard-00-00-jb3bl.mongodb.net:27017,"
    "appxydb-shard-00-01-jb3bl.mongodb.net:27017,"
    "appxydb-shard-00-02-jb3bl.mongodb.net:27017/"
    "admin?authSource=admin&replicaSet=appxydb-shard-0&ssl=true"
)

print("🔌 正在尝试连接（强制开启 TLS/SSL）...")

try:
    # 指定 ssl=True，并忽略证书验证（解决自签名证书问题）
    client = pymongo.MongoClient(
        MONGO_URI,
        ssl=True,
        tlsAllowInvalidCertificates=True,  # 允许无效证书（很多公司内部环境需要）
        serverSelectionTimeoutMS=10000
    )
    client.admin.command('ping')
    print("✅ 连接成功！")
    print("📋 数据库列表：", client.list_database_names())
    client.close()

except pymongo.errors.ServerSelectionTimeoutError as e:
    print(f"❌ 超时：{e}")
except Exception as e:
    print(f"❌ 报错：{e}")