'''
Descripttion: 
Author: huchendong
Date: 2026-06-25 14:25:23
LastEditors: huchendong
LastEditTime: 2026-06-25 14:33:59
'''
import logging
logging.basicConfig(
    level= logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers =[
        logging.FileHandler('test.log',encoding='utf-8'),
        logging.StreamHandler()
    ]
)

logging.info("开始执行登录测试了")
logging.debug("这是调试信息")
logging.warning("这是警告信息")
logging.error("这是错误信息")

print("这是普通的 print 信息")