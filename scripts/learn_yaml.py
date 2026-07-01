'''
Descripttion: 
Author: huchendong
Date: 2026-06-25 16:15:58
LastEditors: huchendong
LastEditTime: 2026-06-25 16:28:46
'''
import yaml
from pathlib import Path
import requests

config_path = Path(__file__).parent / "config.yaml"
with open(config_path,"r", encoding = 'utf-8') as f:
    config = yaml.safe_load(f)

print("读取到的整个配置",config)
print("环境地址：", config['base_url'])
print("超时时间:", config['timeout'])

first_user = config['users'][0]
print("第一个用户的名字:", first_user['name'])
print("第一个用户密码:", first_user['password'])



url = config['base_url'] + "/get"
resp = requests.get(url, timeout=config['timeout'])
print("请求状态码:", resp.status_code)
print("请求的完整 URL:", resp.url)