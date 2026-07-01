'''
Descripttion: 
Author: huchendong
Date: 2026-06-25 16:55:00
LastEditors: huchendong
LastEditTime: 2026-06-25 17:25:27
'''
import pytest

@pytest.fixture(scope="session")
def my_token():
    print("\n(fixture 正在执行，准备返回数据。。。) ")
    return "abc-123-xyz"

def test_use_token(my_token):
    print(f"测试用例拿到的数据是：{my_token}")
    assert my_token == "abc-123-xyz"

def test_use_token_again(my_token):
    print(f"另一个测试也拿到了同样的数据：{my_token}")
    assert my_token == "abc-123-xyz"



# 这个测试会跑 3 遍！
@pytest.mark.parametrize("username, password", [
    ("admin", "123456"),
    ("guest", "654321"),
    ("test", "111111")
])
def test_login(username, password):
    print(f"\n正在测试登录：用户名={username}, 密码={password}")
    # 假装做校验：用户名长度必须大于 0
    assert len(username) > 0
    # 假装密码不是空的
    assert len(password) > 0