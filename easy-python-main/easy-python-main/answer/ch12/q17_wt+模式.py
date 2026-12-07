"""
第12章 文件操作 - 练习17：wt+模式（参考答案）
"""

import os

test_file = '__test_wt_plus.txt'

# === w+ 模式 ===
print("=== w+ 模式 ===")
with open(test_file, 'w+', encoding='utf-8') as f:
    # 写入内容
    f.write('Hello Python!\n')
    f.write('文件读写真有趣！\n')

    # 查看指针位置
    pos = f.tell()
    print(f"写入后指针位置: {pos}")

    # 直接 read()，读不到内容（指针在末尾）
    content = f.read()
    print(f"直接read: '{content}'（空字符串，因为指针在末尾）")

    # seek(0) 回到开头
    f.seek(0)
    pos = f.tell()
    print(f"seek(0)后指针位置: {pos}")

    # 重新读取
    content = f.read()
    print(f"重新read: '{content}'")

# === 演示 w+ 会清空已有文件 ===
print("\n=== w+会清空已有文件 ===")

# 先写入一些内容
with open(test_file, 'w', encoding='utf-8') as f:
    f.write('原始内容\n')

print("原始文件内容:")
with open(test_file, 'r', encoding='utf-8') as f:
    print(f"  '{f.read().strip()}'")

# 用 w+ 打开，原内容被清空
with open(test_file, 'w+', encoding='utf-8') as f:
    f.seek(0)
    content = f.read()
    print(f"w+打开后read: '{content}'（原内容已被清空）")
    f.write('新内容\n')

print("w+写入后:")
with open(test_file, 'r', encoding='utf-8') as f:
    print(f"  '{f.read().strip()}'")

# 清理
os.remove(test_file)
print("\n测试文件已清理")
