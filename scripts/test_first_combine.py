'''
Descripttion: 
Author: huchendong
Date: 2026-06-26 13:35:05
LastEditors: huchendong
LastEditTime: 2026-06-26 14:54:27
'''
import pytest
import requests
import yaml
from pathlib import Path

@pytest.fixture(scope ="session")
def config():
    config_path = Path(__file__).parent / "config.yaml"
    with open(config_path,"r",encoding="utf-8") as f:
        return yaml.safe_load(f)
    

def test_get_request(config):
    url = config['base_url'] 
    print(f"\n 从配置里拿到的完整url:{url}")
    resp = requests.get(url,timeout = config['timeout'])
    assert resp.status_code == 200

    print(f"\n 请求成功！ 状态码：{resp.status_code}")
    
    


