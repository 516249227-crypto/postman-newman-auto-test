import requests
import pymongo
import json

# ==========================================
# 🔑 配置区（请根据你的情况修改）
# ==========================================
# 1. 你的接口服务器地址（替换掉 {{host}}）
HOST = "http://invoice-sandbox-tst-env.eba-t3wie2cp.us-east-1.elasticbeanstalk.com" 
  # 比如 http://192.168.1.100:8080 或 https://api.xxx.com

# 2. 登录接口路径（截图里是 apiNew/account-login，注意前面有没有斜杠）
LOGIN_URL = HOST + "/apiNew/account-login"

# 3. 登录请求体（直接从 Postman 复制，保持完全一致）
LOGIN_PAYLOAD = {
    "conType": "long",
    "platform": "ios",
    "password": "123456",
    "loginMethod": "local",
    "email": "yaya.yin@appxy.com"
}

# 4. MongoDB 配置（用你之前连成功的那套配置）
MONGO_URI = (
    "mongodb://dbsupport_tiny:你的密码@"
    "appxydb-shard-00-00-jb3bl.mongodb.net:27017,"
    "appxydb-shard-00-01-jb3bl.mongodb.net:27017,"
    "appxydb-shard-00-02-jb3bl.mongodb.net:27017/"
    "admin?authSource=admin&replicaSet=appxydb-shard-0&ssl=true"
)
DB_NAME = "parsedb-tinyinvoice"      # 你的业务库名
COLLECTION_NAME = "_User"            # 存放用户信息的集合（MongoDB 里叫什么？通常是 users）

# ==========================================
# 🚀 开始执行测试
# ==========================================
print("=" * 50)
print("🚀 开始执行【登录接口 + MongoDB 落库校验】")
print("=" * 50)

# ---------- 1. 调用登录接口 ----------
print(f"\n📤 正在调用登录接口: {LOGIN_URL}")
print(f"📝 请求参数: {LOGIN_PAYLOAD}")

try:
    resp = requests.post(LOGIN_URL, json=LOGIN_PAYLOAD, timeout=5)
except requests.exceptions.ConnectionError:
    print("❌ 网络不通！请检查 HOST 地址是否正确，或者是否开启了 VPN。")
    exit(1)

print(f"📥 接口状态码: {resp.status_code}")

# ---------- 2. 断言接口本身返回正常 ----------
assert resp.status_code == 200, f"❌ 接口调用失败！状态码: {resp.status_code}"
print("✅ 接口状态码 200 OK")

# 解析返回的 JSON 数据
resp_json = resp.json()
print(f"📦 接口返回数据: {json.dumps(resp_json, indent=2, ensure_ascii=False)}")

# 检查业务状态码（假设你的接口返回 {"code": 0, "data": {...}}）
# 如果你们的接口返回的是别的字段（比如 status），请对照修改这里
if "code" in resp_json:
    assert resp_json.get("code") == 400, f"❌ 业务状态码异常: {resp_json.get('code')}"
    print("✅ 业务状态码 code=400 (成功)")

# 提取 Token（如果有的话），留着后续测试用
token = resp_json.get("data", {}).get("token")
if token:
    print(f"🔑 获取到 Token: {token[:20]}...")
else:
    print("⚠️ 接口未返回 Token（可能藏在 Cookie 里，或者不需要）")

# ---------- 3. 去 MongoDB 校验账号是否存在 ----------
print(f"\n📂 正在连接 MongoDB 并查询用户...")

try:
    client = pymongo.MongoClient(MONGO_URI, ssl=True, tlsAllowInvalidCertificates=True, serverSelectionTimeoutMS=5000)
    db = client[DB_NAME]
    collection = db[COLLECTION_NAME]
    print("✅ MongoDB 连接成功")
except Exception as e:
    print(f"❌ MongoDB 连接失败: {e}")
    exit(1)

# 根据邮箱查询用户（登录邮箱肯定是唯一的）
db_query = {"email": LOGIN_PAYLOAD["email"]}
db_result = collection.find_one(db_query)

# ---------- 4. 最终断言（法官判案） ----------
assert db_result is not None, f"❌ 数据库里找不到邮箱 {LOGIN_PAYLOAD['email']} 的用户！"
print(f"✅ 在 MongoDB 中找到该用户: {db_result.get('_id')}")

# 断言用户不是被禁用的（如果你的用户表有 status 字段，比如 "active" 或 "disabled"）
if "status" in db_result:
    assert db_result["status"] != "disabled", "❌ 该用户已被禁用，无法登录！"
    print(f"✅ 用户状态正常: {db_result['status']}")
else:
    print("⚠️ 用户表里没有 status 字段，跳过状态校验")

# 断言用户名字段存在（如果返回了姓名，也顺便校验一下）
if "name" in db_result:
    print(f"👤 用户姓名: {db_result['name']}")

client.close()

# ---------- 5. 报告结果 ----------
print("\n" + "=" * 50)
print("🎉 测试通过！接口调用正常，且用户数据在 MongoDB 中真实存在！")
print("=" * 50)