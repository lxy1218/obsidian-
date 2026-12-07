"""
第12章 文件操作 - 练习16：rt+模式（参考答案）
"""

import os

test_file = '__test_rt_plus.txt'

# === 先创建测试文件 ===
with open(test_file, 'w', encoding='utf-8') as f:
    f.write('Hello World')

# === r+ 模式：先读后写 ===
print("=== r+模式：先读后写 ===")
with open(test_file, 'r+', encoding='utf-8') as f:
    content = f.read()
    print(f"读取内容: {content}")
    # 此时指针在末尾，写入相当于追加
    f.write(', 追加的内容')

with open(test_file, 'r', encoding='utf-8') as f:
    print(f"写入追加后: {f.read()}")

# === r+ 模式：seek后覆盖 ===
print("\n=== r+模式：seek后覆盖 ===")
with open(test_file, 'r+', encoding='utf-8') as f:
    f.seek(0)  # 移到开头
    f.write('XXXXX')  # 覆盖前5个字符

with open(test_file, 'r', encoding='utf-8') as f:
    print(f"覆盖后: {f.read()}")

# === r+ 打开不存在的文件 ===
print("\n=== r+打开不存在的文件 ===")
try:
    with open('__not_exist_file.txt', 'r+', encoding='utf-8') as f:
        pass
except FileNotFoundError:
    print("FileNotFoundError: 文件不存在")

# 清理
os.remove(test_file)
print("\n测试文件已清理")
