"""
第12章 文件操作 - 练习6：read方法（参考答案）
"""

import os

test_file = '__test_read.txt'

# 创建测试文件
with open(test_file, 'w', encoding='utf-8') as f:
    f.write('春眠不觉晓\n')
    f.write('处处闻啼鸟\n')
    f.write('夜来风雨声\n')
    f.write('花落知多少\n')

# === 读取全部内容 ===
print("=== 读取全部内容 ===")
with open(test_file, 'r', encoding='utf-8') as f:
    content = f.read()
    print(content)

# === 分次读取 ===
print("=== 读取前5个字符 ===")
with open(test_file, 'r', encoding='utf-8') as f:
    part1 = f.read(5)
    print(repr(part1))
    print(f"当前位置: {f.tell()}")

    print("=== 再读10个字符 ===")
    part2 = f.read(10)
    print(repr(part2))
    print(f"当前位置: {f.tell()}")

    # 读到文件末尾
    print("=== 读取剩余全部 ===")
    rest = f.read()
    print(repr(rest))

    # 再读就是空字符串
    print("=== 已到末尾，再读 ===")
    empty = f.read()
    print(f"返回: {repr(empty)}（空字符串）")

# 清理
os.remove(test_file)
print(f"\n测试文件已清理")
