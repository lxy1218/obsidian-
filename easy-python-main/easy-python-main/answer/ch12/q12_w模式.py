"""
第12章 文件操作 - 练习12：w模式（参考答案）
"""

import os
from datetime import date

test_file = '__test_w_mode.txt'

# === 第一次写入 ===
with open(test_file, 'w', encoding='utf-8') as f:
    f.write(f'{date.today()}\n')
    f.write('今天天气很好，我学习了Python文件操作。\n')
    f.write('收获很大！\n')

# 读取验证
print("=== 第一次写入 ===")
with open(test_file, 'r', encoding='utf-8') as f:
    print(f.read())

# === 用 writelines() 写入多行 ===
with open(test_file, 'w', encoding='utf-8') as f:
    lines = ['第一行内容\n', '第二行内容\n', '第三行内容\n']
    f.writelines(lines)  # writelines 不会自动加换行符

print("=== writelines写入 ===")
with open(test_file, 'r', encoding='utf-8') as f:
    print(f.read())

# === 第二次用 w 模式（覆盖） ===
with open(test_file, 'w', encoding='utf-8') as f:
    f.write('这是新内容，旧内容已被覆盖。\n')

print("=== 第二次写入（覆盖） ===")
with open(test_file, 'r', encoding='utf-8') as f:
    print(f.read())

print("⚠️ w模式会清空原文件！请谨慎使用。")

# 清理
os.remove(test_file)
print("测试文件已清理")
