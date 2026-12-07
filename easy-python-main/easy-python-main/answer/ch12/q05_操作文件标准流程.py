"""
第12章 文件操作 - 练习5：操作文件标准流程（参考答案）
"""

import os

test_file = '__test_standard_flow.txt'

# === 写入文件（标准三步） ===
# 第一步：打开文件
f = open(test_file, 'w', encoding='utf-8')
# 第二步：写入内容
f.write('你好，Python！\n')
f.write('文件操作很简单。\n')
f.write('这是第三行。\n')
# 第三步：关闭文件
f.close()
print("--- 写入完成 ---")

# === 读取文件（标准三步） ===
f = open(test_file, 'r', encoding='utf-8')
content = f.read()
f.close()
print("--- 读取内容 ---")
print(content)
print("--- 文件已关闭 ---")

# === 用 try-finally 确保文件关闭（更安全的写法） ===
print("\n--- try-finally 方式 ---")
f = open(test_file, 'r', encoding='utf-8')
try:
    lines = f.readlines()
    for i, line in enumerate(lines, 1):
        print(f"第{i}行: {line.strip()}")
finally:
    f.close()
    print("文件已安全关闭（即使出错也会执行）")

# 清理
os.remove(test_file)
print(f"\n测试文件 '{test_file}' 已删除")
