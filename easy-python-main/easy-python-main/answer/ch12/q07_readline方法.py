"""
第12章 文件操作 - 练习7：readline方法（参考答案）
"""

import os

test_file = '__test_readline.txt'

# 创建测试文件
zen_lines = [
    'Beautiful is better than ugly.',
    'Explicit is better than implicit.',
    'Simple is better than complex.',
    'Flat is better than nested.',
    'Readability counts.',
]

with open(test_file, 'w', encoding='utf-8') as f:
    for line in zen_lines:
        f.write(line + '\n')

# === 用 while + readline() 逐行读取 ===
print("=== 逐行读取 ===")
f = open(test_file, 'r', encoding='utf-8')
count = 0
while True:
    line = f.readline()
    if not line:  # 空字符串表示读到末尾
        break
    count += 1
    print(f"第{count}行: {line.strip()}")
f.close()
print(f"共读取了 {count} 行")

# === 对比：readline() 返回值包含 \n ===
print("\n=== readline() 原始返回值 ===")
with open(test_file, 'r', encoding='utf-8') as f:
    raw_line = f.readline()
    print(f"原始值: {repr(raw_line)}")
    print(f"strip后: {repr(raw_line.strip())}")

# 清理
os.remove(test_file)
print(f"\n测试文件已清理")
