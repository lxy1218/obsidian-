"""
第6章 数据容器 - 练习27：切片语法
知识点：步长切片、反转字符串
"""

s = "0123456789"

# 1. 基本切片
print("=== 基本切片 ===")
print(f"前5个: {s[:5]}")
print(f"后5个: {s[5:]}")
print(f"第3到第7个: {s[2:9]}")

# 2. 步长切片
print("\n=== 步长切片 ===")
print(f"隔一个取一个: {s[::2]}")
print(f"隔两个取一个: {s[::3]}")

# 3. 反转字符串
print("\n=== 反转字符串 ===")
text = "Hello Python"
print(f"原字符串: {text}")
print(f"反转后: {text[::-1]}")

# 4. 回文判断
print("\n=== 回文判断 ===")
words = ["上海自来水来自海上", "你好世界"]
for word in words:
    if word == word[::-1]:
        print(f'"{word}" 是回文！')
    else:
        print(f'"{word}" 不是回文')

# 5. 列表切片
print("\n=== 列表切片 ===")
nums = list(range(10))
print(f"原列表: {nums}")
print(f"前5个: {nums[:5]}")
print(f"反转: {nums[::-1]}")
