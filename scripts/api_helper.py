'''
Descripttion: 
Author: huchendong
Date: 2026-06-22 13:52:05
LastEditors: huchendong
LastEditTime: 2026-06-22 13:53:39
'''
import requests
import json
import time

# 这是我们第一个工具函数：用来调用别人的API，并把结果存下来
def fetch_post_data(post_id):
    """
    功能：调用免费的JSONPlaceholder接口，获取指定ID的帖子数据
    参数：post_id (数字)
    返回：成功返回 字典数据，失败返回 None
    """
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    
    try:
        print(f"⏳ 正在请求第 {post_id} 条数据...")
        # 设置超时时间，避免卡死（面试常问为什么要设超时）
        response = requests.get(url, timeout=5)
        
        # 判断状态码，不是200就报错
        if response.status_code == 200:
            data = response.json()
            print(f"✅ 请求成功！标题是：{data.get('title')[:20]}...")
            return data
        else:
            print(f"❌ 请求失败，状态码：{response.status_code}")
            return None
            
    except requests.exceptions.Timeout:
        print("❌ 请求超时了，服务器没反应")
        return None
    except Exception as e:
        print(f"❌ 发生了未知错误：{e}")
        return None

# 这是咱们今天要执行的入口
if __name__ == "__main__":
    # 我们调用一下这个函数，试试抓取ID为 1 的帖子
    result = fetch_post_data(1)
    
    # 如果抓到了，就把它保存成一个本地JSON文件（这就是“数据持久化”）
    if result:
        with open("post_data.json", "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=4)
            print("💾 数据已保存到当前目录的 post_data.json 文件中！")
            