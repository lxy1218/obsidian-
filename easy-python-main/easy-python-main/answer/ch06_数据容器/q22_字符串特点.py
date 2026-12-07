"""
第6章 数据容器 - 练习22：字符串特点
知识点：字符串的不可变性
"""

# 1. 不可变性验证
print("=== 不可变性验证 ===")
s = "Hello"
print("尝试修改字符串的第一个字符...")
try:
    s[0] = "h"
except TypeError as e:
    print(f"捕获异常: {e}")

# 2. 正确的"修改"方式
print("\n=== 正确的\"修改\"方式 ===")
s = "Hello"
new_s = s.lower()
print(f"原字符串: {s}")
print(f"新字符串: {new_s}")
print(f"原字符串没变: {s}")

# 3. replace不修改原字符串
print("\n=== replace不修改原字符串 ===")
s = "Hello World"
new_s = s.replace("World", "Python")
print(f"原字符串: {s}")
print(f"替换后: {new_s}")
print(f"原字符串没变: {s}")

# 4. id验证
print("\n=== id验证 ===")
s = "Hello"
id_before = id(s)
print(f"修改前id: {id_before}")
s = s + " World"
id_after = id(s)
print(f"修改后id: {id_after}")
print("是不同的对象！" if id_before != id_after else "是同一个对象")
