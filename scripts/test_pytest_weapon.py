'''
Descripttion: 
Author: huchendong
Date: 2026-06-25 16:41:07
LastEditors: huchendong
LastEditTime: 2026-06-25 16:43:05
'''
def test_assert_demo():
    assert 1 +1 == 2
def test_assert_fail():
    assert 1 +1 == 3
def test_assert_string():
    assert "hello".upper() == "HELLO"