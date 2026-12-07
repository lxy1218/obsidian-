"""
第8章 函数进阶 - 练习21：直接赋值
知识点：直接赋值只是创建引用（id相同）
"""

# 1. 直接赋值
print("=== 直接赋值 ===")
a = [1, 2, 3]
b = a
print(f"a 的 id: {id(a)}")
print(f"b 的 id: {id(b)}  ← 相同！")
print(f"a is b: {a is b}")

# 2. 修改 b
print("=== 修改 b ===")
b[0] = 99
print(f"b[0] = 99")
print(f"a = {a}  ← a 也变了")
print(f"b = {b}")

# 3. 新建列表
print("=== 新建列表 ===")
c = [1, 2, 3]
print(f"c = {c}")
print(f"a is c: {a is c}  ← 不是同一个对象")
print(f"a == c: {a == c}  ← 内容也不同了（a已被修改）")
