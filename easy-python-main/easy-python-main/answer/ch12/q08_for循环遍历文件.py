"""
第12章 文件操作 - 练习8：for循环遍历文件（参考答案）
"""

import os

test_file = '__test_for_loop.txt'

# 创建测试文件
text = """Python is a powerful programming language.
It is widely used in web development.
Data science and machine learning love Python.
The syntax is clean and easy to read.
Let us learn Python together!
"""

with open(test_file, 'w', encoding='utf-8') as f:
    f.write(text)

# === 用 for 循环遍历文件 ===
line_count = 0
word_count = 0
char_count = 0

with open(test_file, 'r', encoding='utf-8') as f:
    for line in f:
        line_count += 1
        words = line.split()
        word_count += len(words)
        char_count += len(line.strip())  # 不含换行符

print("=== 文件统计 ===")
print(f"总行数: {line_count}")
print(f"总单词数: {word_count}")
print(f"总字符数: {char_count}")

# 对比：一次性读取 vs for循环
print("\n=== 对比验证 ===")
with open(test_file, 'r', encoding='utf-8') as f:
    content = f.read()
    lines = content.strip().split('\n')
    print(f"read()方式 - 行数: {len(lines)}, 单词数: {len(content.split())}")

# 清理
os.remove(test_file)
print(f"\n测试文件已清理")
