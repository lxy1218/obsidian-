"""
第6章 数据容器 - 练习20：元组VS列表
知识点：元组与列表的性能对比、time模块
"""

import time
import sys

# 1. 创建速度对比
print("=== 创建速度对比 ===")
n = 1_000_000

start = time.time()
t = tuple(range(n))
tuple_time = time.time() - start
print(f"创建元组耗时: {tuple_time:.4f}秒")

start = time.time()
lst = list(range(n))
list_time = time.time() - start
print(f"创建列表耗时: {list_time:.4f}秒")

if tuple_time < list_time:
    print("元组创建速度更快！")
else:
    print("列表创建速度更快！")

# 2. 内存占用对比
print("\n=== 内存占用对比 ===")
tuple_size = sys.getsizeof(t)
list_size = sys.getsizeof(lst)
print(f"元组占用内存: {tuple_size} 字节")
print(f"列表占用内存: {list_size} 字节")
if tuple_size < list_size:
    print("元组更省内存！")
else:
    print("列表更省内存！")

# 3. 总结
print("\n=== 总结 ===")
print("元组优势：创建快、内存少、数据安全（不可变）")
print("列表优势：灵活、可增删改")
