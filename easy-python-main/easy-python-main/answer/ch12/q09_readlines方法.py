"""
第12章 文件操作 - 练习9：readlines方法（参考答案）
"""

import os

test_file = '__test_readlines.txt'

# 创建测试文件
with open(test_file, 'w', encoding='utf-8') as f:
    f.write('床前明月光\n')
    f.write('疑是地上霜\n')
    f.write('举头望明月\n')
    f.write('低头思故乡\n')

# === 用 readlines() 读取所有行 ===
with open(test_file, 'r', encoding='utf-8') as f:
    lines = f.readlines()

print("=== 原始行列表 ===")
print(lines)

print("\n=== 正序打印 ===")
for i, line in enumerate(lines, 1):
    print(f"第{i}行: {line.strip()}")

print("\n=== 倒序打印 ===")
reversed_lines = lines[::-1]
for i, line in enumerate(reversed_lines, 1):
    print(f"第{i}行: {line.strip()}")

# 清理
os.remove(test_file)
print(f"\n测试文件已清理")
