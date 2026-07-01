'''
Descripttion: 
Author: huchendong
Date: 2026-06-26 21:59:00
LastEditors: huchendong
LastEditTime: 2026-06-26 22:15:36
'''
import mongomock


client = mongomock.MongoClient()
db = client["test_db"]
collection = db['users']

test_doc ={
    "name":"王五",
    "age":25,
    "tag":"auto_test"
}

insert_result = collection.insert_one(test_doc)
print(f"插入的文档ID:{insert_result.inserted_id}")

found = collection.find_one({"name":"王五"})
print(f"查询结果：{found}")

assert found is not None, "❌ 数据没有落库！"
assert found['name'] == "王五",f"❌ 名字不对！实际是 {found.get('name')}！"
assert found['age'] == 25, f"❌ 年龄不对！实际是 {found.get('age')}"

# 5. 清理（删除测试数据 —— 类似于 SQL 里的 DELETE）
delete_result = collection.delete_many({"tag": "auto_test"})
print(f"🧹 清理了 {delete_result.deleted_count} 条测试数据")

# 关闭连接（因为用的是内存模拟，其实不关也自动释放，但好习惯留着）
client.close()



