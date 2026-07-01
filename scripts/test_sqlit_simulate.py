'''
Descripttion: 
Author: huchendong
Date: 2026-06-26 21:09:08
LastEditors: huchendong
LastEditTime: 2026-06-26 21:52:41
'''
import sqlite3

conn = sqlite3.connect(':memory:')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER 
               )
''')

cursor.execute("insert into users(name,age) values ('张三',18)")
cursor.execute("insert into users(name,age) values ('李四',20)")
conn.commit()


cursor.execute("SELECT * FROM users WHERE name='张三'")
result = cursor.fetchone()

# 5. 断言（模拟 Pytest 里的 assert）
print(f"查询结果: {result}")
assert result is not None, "❌ 数据没有落库！"
assert result[1] == "张三", "❌ 名字不对！"
assert result[2] == 18, "❌ 年龄不对！"
print("✅ 第一步：SQLite 模拟 MySQL 落库校验成功！")

cursor.execute("delete from users where name = '张三'")
conn.commit()
cursor.execute("select count(*) from users")
count = cursor.fetchone()[0]
print(f"✅ 清理后，表内剩余 {count} 条数据")

# 关闭连接（释放内存）
cursor.close()
conn.close()