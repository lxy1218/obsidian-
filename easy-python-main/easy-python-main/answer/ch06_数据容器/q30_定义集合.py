"""
第6章 数据容器 - 练习30：定义集合
知识点：set()和{}创建集合、空集合陷阱
"""

# 1. 花括号创建
print("=== 花括号创建 ===")
fruits = {'苹果', '香蕉', '橙子'}
print(f"水果集合: {fruits}")
print(f"类型: {type(fruits)}")

# 2. set()创建
print("\n=== set()创建 ===")
from_list = set([1, 2, 3, 4, 5])
print(f"从列表创建: {from_list}")
from_str = set("hello")
print(f"从字符串创建: {from_str}")

# 3. 空集合陷阱
print("\n=== 空集合陷阱 ===")
a = {}
b = set()
print(f"a = {{}} 的类型: {type(a)}  ← 这是字典！")
print(f"b = set() 的类型: {type(b)}  ← 这才是空集合！")

# 4. 自动去重
print("\n=== 自动去重 ===")
s = {1, 2, 2, 3, 3, 3}
print(f"创建时有重复: {s}（自动去重了）")
