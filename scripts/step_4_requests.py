'''
Descripttion: 
Author: huchendong
Date: 2026-06-25 15:15:25
LastEditors: huchendong
LastEditTime: 2026-06-25 15:31:30
'''
import requests


resp = requests.get("https://httpbin.org/get")
print("==== 任务一：看返回结果 ====")
print("状态码：",resp.status_code)
print("返回的原始字符串(前50个字符):",resp.text[:50])
print("转成字典后的类型:",type(resp.json()))  # <class 'dict'>
print("字典里的 'url' 字段:",resp.json()['url'])  # 打印出请求的地址