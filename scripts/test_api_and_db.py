'''
Descripttion: 
Author: huchendong
Date: 2026-06-26 22:34:41
LastEditors: huchendong
LastEditTime: 2026-06-26 22:54:40
'''
import requests
import sqlite3
import json

# ==========================================
# 1. 准备工作：创建内存数据库（模拟业务库）
# ==========================================

conn = sqlite3.connect(':memory:')
cursor = conn.cursor()


# 创建一张用户表（模拟真实的业务表）
cursor.execute('''
    CREATE TABLE users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        age INTEGER
    )
''')
print("✅ 模拟数据库已准备就绪")



# ==========================================
# 2. 核心业务：调用接口（模拟注册请求）
# ==========================================

# 假设这是你要测试的注册接口，我们往 httpbin 发请求，它会原样返回我们的数据

url = "https://httpbin.org/post"
request_data ={
    "username":"auto_test_user",
    "age":30
}

print(f"正在调用注册接口，数据：{request_data}")
resp = requests.post(url,json=request_data)


# ==========================================
# 3. 落库校验（这就是自动化测试的灵魂！）
# ==========================================
# 第一步：断言接口返回 200

assert resp.status_code == 200, f"❌ 接口调用失败！状态码：{resp.status_code}"
print("✅ 接口返回 200")


response_json = resp.json()
api_username = response_json['json']['username']
api_age = response_json['json']['age']
print(f"📥 接口返回的用户名：{api_username}，年龄：{api_age}")

# 第三步：模拟“业务代码写入数据库”
# （真实情况是接口后端代码会写库，这里我们手动模拟“落库”这个动作）
cursor.execute(
    "INSERT INTO users (username, age) VALUES (?, ?)",
    (api_username, api_age)
)
conn.commit()
print("💾 数据已模拟写入数据库")

# 第四步：去数据库查出来，验证是否存对了！
cursor.execute("SELECT username, age FROM users WHERE username=?", (api_username,))
db_result = cursor.fetchone()


# 第五步：法官判案（数据库断言）
assert db_result is not None, "❌ 数据库里没有查到刚注册的用户！"
db_username, db_age = db_result

assert db_username == api_username, f"❌ 数据库用户名不匹配！接口是 {api_username}，数据库是 {db_username}"
assert db_age == api_age, f"❌ 数据库年龄不匹配！接口是 {api_age}，数据库是 {db_age}"

print("🎉 落库校验全部通过！接口数据和数据库数据完全一致！")


# ==========================================
# 6. 清理（测试的基本素养：不留垃圾）
# ==========================================
cursor.execute("DELETE FROM users WHERE username=?", (api_username,))
conn.commit()
cursor.execute("SELECT COUNT(*) FROM users")
count = cursor.fetchone()[0]
print(f"🧹 测试数据已清理，当前表内剩余 {count} 条记录")

# 关闭连接
cursor.close()
conn.close()
print("🏁 闭环测试结束！")