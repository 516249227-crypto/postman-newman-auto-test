# '''
# Descripttion: 
# Author: huchendong
# Date: 2026-06-22 14:35:22
# LastEditors: huchendong
# LastEditTime: 2026-06-23 13:06:06
# '''
# #name = input()
# #print('hello,world', name)
# #print('1024*768=', 1024*768)
# #print('I\'m ok!')
# #print('I\'M LEARNING PYTHON.')
# #print(r'\\\\\\\\\\\\\\\\t\\\\\\\\')
# #print('中文测试')
# #!/usr/bin/env python3
# # -*- coding: utf-8 -*-
# # print('%2d-%02d' % (3, 1))
# # print('%.2f' % 3.1415926)
# # s1 = 72
# # s2 = 85
# # r = (s2-s1)/s1*100
# # print(f'提高了{r:.1f}%')
# # print('%.1f%%'%r)


# # l = [['APPLE','GOOGLE','MICROSOFT'],['JAVA','PYTHON','RUBY','PHP'],['Adam', 'Bart', 'Bob']]
# # print(l[0][2])
      

# # height = 1.61
# # weight = 52.5
# # bmi = weight/(height*height)
# # if bmi < 18.5:
# #     print("过轻")
# # elif 18.5 <= bmi < 25:
# #     print("正常")
# # elif 25 <= bmi < 28:
# #     print("过重")
# # elif 28 <= bmi < 32:
# #     print("肥胖")
# # else:                             # bmi >= 32
# #     print("严重肥胖")


# # sum = 0
# # n = 99
# # while n > 0:
# #     sum = sum + n
# #     n = n - 2
# # print(sum)



# # sum = 0 
# # for x in range(101):
# #     sum = sum + x
# # print(sum)

# # l = ['ben','lisa','kally']
# # for name in l:
# #     print('hello,'+ name + '!')

# # i = 0
# # while i < len(l):
# #     print(f'hello,{l[i]}!')
# #     i += 1
    

# # n =  1
# # while n <= 100:
# #     if n > 10:
# #         break
# #     print(n)
# #     n = n + 1
# # print('end')


# # n = 0
# # while n < 10:
# #     n = n + 1
# #     if n % 2 == 0:
# #         continue
# #     print(n)


# # import math
# # def quadratic(a,b,c):
# #     if a == 0:
# #         raise ValueError("a 不能为 0，这不是一元二次方程")
# #     delta = b**2 - 4*a*c
# #     if delta < 0:
# #         raise ValueError("方程无实数根，判别式 Δ < 0")
# #     sqrt_delta = math.sqrt(delta)
# #     x1 = (-b + sqrt_delta)/(2*a)
# #     x2 = (-b - sqrt_delta)/(2*a)
# #     return x1,x2

# # print(quadratic(1,-4,4))


# # def mul(*args):
# #     if len(args) ==0:
# #         raise TypeError("至少需要传入一个参数")
# #     result = 1
# #     for num in args:
# #         result *= num
# #     return result

# # print('mul(5)=',mul(5))
# # print('mul(5,6)=',mul(5,6))
# # print('mul(5,6,7)=',mul(5,6,7))
# # print('mul(5,6,7,9)=',mul(5,6,7,9))
# # if mul(5)!=5:
# #     print('mul(5)测试失败！')
# # elif mul(5,6)!=30:
# #     print('mul(5,6,)测试失败！')
# # elif mul(5,6,7)!=210:
# #     print('mul(5,6,7)测试失败')
# # elif mul(5,6,7,9) !=1890:
# #     print('mul(5,6,7,9)测试失败！')
# # else:
# #     try:
# #         mul()
# #         print('mul()测试失败！')
# #     except TypeError:
# #         print('测试成功！')
 
# # def fact(n):
# #   if n==1:
# #    return 1
# #   return n * fact(n-1)

# # print(fact(7))

# # def move(n,a,b,c):
# #     if n == 1:
# #         print(a,'-->',c)
# #     else:
# #         move(n-1,a,c,b)
# #         print(a,'-->',c)
# #         move(n-1,b,a,c)



# def trim(s):
#     if s == '':
#         return ''
#     left = 0
#     while left < len(s) and s[left] == ' ':
#         left += 1
    
#     if left == len(s):
#         return ''
    
#     right = len(s) - 1
#     while right >= 0 and s[right] ==' ':
#         right -= 1
#     return s[left:right+1]

# if trim('hello ')!='hello':
#     print('测试失败！')
# elif trim(' hello')!='hello':
#     print('测试失败！')
# elif trim(' hello ') != 'hello':
#     print('测试失败！')
# elif trim(' hello world ') != 'hello world':
#     print('测试失败！')
# elif trim('') != '':
#     print('测试失败！')
# elif trim('  ') != '':
#     print('测试失败！')
# else:
#     print('测试成功！')


# def findMinAndMax(L):

#     if not L:
#         return (None,None)
    
#     min_val = L[0]
#     max_val = L[0]

#     for x in L[1:]:
#         if x < min_val:
#             min_val = x
#         if x > max_val:
#             max_val = x
        
#     return (min_val, max_val)
    

# if findMinAndMax([]) != (None, None):
#       print('测试失败!')
# elif findMinAndMax([7]) != (7, 7):
#      print('测试失败!')
# elif findMinAndMax([7, 1]) != (1, 7):
#      print('测试失败!')
# elif findMinAndMax([7, 1, 3, 9, 5]) != (1, 9):
#      print('测试失败!')
# else:
#      print('测试成功!')

# l1 = ['hello','world',18,'Apple',None]
# l2 = [s.lower() for s in l1 if isinstance(s,str)]


# print(l2)
# if l2 == ['hello','world','apple']:
#     print('测试通过！')
# else:
#     print('测试失败！')



# L = [('Bob',75),('Adam',92),('Bart',66),('lisa',88)]
# def by_name(t):
#     return t[0]
# def by_score(t):
#     return -t[1]


# L2 = sorted(L,key=by_name)
# print(L2)

# L2 = sorted(L,key=by_score)
# print(L2)

# L = list(filter(lambda n: n % 2 == 1, range(1, 20)))
# print(L)



# class Car:
#     def __init__(self, name, color):
#         self.name = name
#         self.color = color
#     def run(self):
#         print(f"{self.color}的{self.name}正在狂飙！ ")

# my_car = Car("宝马","黑色")
# neighbors_car = Car("别克","紫色")

# my_car.run()
# neighbors_car.run()


# class Student:
#     def __init__(self, name):
#         self.name = name
#         self.score = 0
#     def do_homework(self):
#         print(f"{self.name      }写作业好辛苦！！！！")
# s1 = Student("yinya")
# s2 = Student("lele")

# s1.do_homework()
# s2.do_homework()

# class Student(object):
#     pass

# s = Student()
# s.name = 'yaya'
# print(s.name)



# class Student:
#     __slots__ = ('name','age')

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
# s = Student("小明",18)
# s.name = "大明"
# s.age = 20
# s.score = 100


# class Student:
#     def __init__(self,age):
#         self._age = age
    
#     @property
#     def age(self):
#         return self.age_age
    
#     # @age.setter
#     def age(self, value):
#         if value < 0:
#             raise ValueError('年龄不能为负数！！！')
#         self._age = value



# s = Student(18)

# print(s.age)

# s.age = 20
# print(s.age)



# class A:
#     def say(self):
#         print("A")
# class B(A):
#     def say(self):
#         print("B")
#         super().say()

# class C(A):
#     def say(self):
#         print("C")
#         super().say()

# class D(C,B):
#     def say(self):
#         print("D")
#         super().say()

# d=D()
# d.say()




# class CountDown:
#     def __init__(self,start):
#         self.current = start

#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.current < 0:
#             raise StopIteration
#         num = self.current
#         self.current -= 1
#         return num
    
# for i in CountDown(3):
#     print(i)




# class Point:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
    
#     def __repr__(self):
#         return f"Point({self.x},{self.y})"
    
#     def __add__(self, other):
#         return Point(self.x+ other.x,self.y+other.y)
    
#     def __call__(self, times):
#         return Point(self.x*times,self.y*times)
    
#     def __mul__(self, other):
#         return Point(self.x*other.x,self.y*other.y)



# P1 = Point(10,20)
# P2 = Point(5,7)


# print("p1 是：",P1)
# print("p2 是：",P2)
# print("P1+P2=", P1+P2)
# p6 = P1(3)
# print("p1 放大 3 倍：", p6) 
# print(P1*P2)



# from enum import Enum

# class HttpStatus(Enum):
#     OK = 200
#     SERVER_ERROR = 500
#     NOT_FOUND = 404


# def check_response(status):
#     if status == HttpStatus.OK:
#         print("接口跑通了")
#     elif status == HttpStatus.NOT_FOUND:
#          print("路径不存在")


# check_response(HttpStatus.NOT_FOUND)


# def add(a, b):
#     """
#     计算两个数的和。

#     示例（文档测试）：
#     >>> add(1, 2)
#     3
#     >>> add(-1, 1)
#     0
#     >>> add(100, 200)
#     300
#     """
#     return a + b

# if __name__ == "__main__":
#     import doctest
#     doctest.testmod(verbose=True)   # verbose=True 表示把测试过程详细打印出来



# with open('config.txt','w',encoding='utf-8') as f:
#     f.write("username=admin\n")
#     f.write("password=123456\n")
# print("写入成功！")

# with open("log.txt",'a',encoding="utf-8") as f:
#     f.write("2026-06-24 10:00:00 用户登录成功\n")
#     f.write("2026-06-24 10:00:00 用户登录成功\n")



# def mul_with_log(*args):
#     result = 1
#     for n in args:
#         result *= n
#     with open('mul_log.txt','a',encoding='utf-8') as f:
#         f.write(f"输入{args},结果是{result}\n")
#     return result

# mul_with_log(5,6)
# mul_with_log(1,2,3,4)
    


# from pathlib import Path
# import time

# base_dir = Path(__file__).parent
# print(f"我的脚本在：{base_dir}")

# today = time.strftime("%Y-%M-%D")
# report_dir = base_dir/"test_reports"/today
# report_dir.mkdir(parents=True,exist_ok=True)
# print(f"报告文件已创建：{report_dir}")

# report_file = report_dir/"test_result.txt"

# with open(report_file,"w",encoding="utf-8") as f:
#     f.write("测试执行时间：2026-04-06 16:05\n")
#     f.write("测试用例总数：10\n")
#     f.write("通过：10\n")
#     f.write("失败：0\n")
#     f.write("✅ 所有接口测试通过！")

# print(f"报告已生成：{report_file}")



# config_path = base_dir/"config.txt"

# if config_path.exists():
#     with open(config_path,'r',encoding="utf-8") as f:
#         lines =  f.readlines()
#         for line in lines:
#             key, value = line.strip().split('=')
#             print(f"从配置读到：{key} = {value}")
# else:
# #     print(f"⚠️ 没找到配置文件：{config_path}")

# import csv
# from io import StringIO

# response__text ="name,age\n张三,18\n李四,20"
# virtual_file = StringIO(response__text)
# reader = csv.reader(virtual_file)
# for row in reader:
#     print(f"读到数据；{row}")
# virtual_file.close()


from io import BytesIO
from PIL import Image
import requests

try:
    resp = requests.get("https://pic.616pic.com/phototwo/00/00/15/618a4a7bb51149657.jpg")
    img_bytes = resp.content

    virtual_img = BytesIO(img_bytes)
    img = Image.open(virtual_img)

    print(f"图片尺寸：{img.size}")

    virtual_img.close()
except Exception as e:
    print(f"如果没网，上面会报错，但重点是理解 bytesIO 的用法错误:{e}")