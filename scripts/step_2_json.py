# '''
# Descripttion: 
# Author: huchendong
# Date: 2026-06-25 13:06:13
# LastEditors: huchendong
# LastEditTime: 2026-06-25 13:23:57
# '''
# import json


# json_string_from_api = '{"name":"小明","age":"18"}'
# print(f"原始数据是字符串：{json_string_from_api}, 类型是：{type(json_string_from_api)}")

# python_dict = json.loads(json_string_from_api)
# print(f"拆包后变成字典:{python_dict},类型是:{type(python_dict)}")
# print(f"通过字典取名字:{python_dict['name']}")
# print("----分割线----")


# send_data = {"username":"admin","password":"123456"}
# print(f"原始数据是字典:{send_data},类型是:{type(send_data)}")

# json_string_to_send = json.dumps(send_data)
# print(f"装包后变成字符:{json_string_to_send}，类型是:{type(json_string_to_send)}")
from concurrent.futures import ThreadPoolExecutor
import requests

def call_api(url):
    return requests.get(url).status_code  # 发个请求，返回状态码

# 开 5 个线程同时去访问同一个地址，模拟“并发”
with ThreadPoolExecutor(max_workers=5) as pool:
    results = list(pool.map(call_api, ["https://liaoxuefeng.com/books/python/built-in-modules/index.html"] * 5))

print(f"5次请求的状态码：{results}")  # 结果全是 200