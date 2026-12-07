"""
第12章 文件操作 - 练习19：at+模式（参考答案）
"""

import os

test_file = '__test_at_plus.txt'

# === 先创建测试文件 ===
with open(test_file, 'w', encoding='utf-8') as f:
    f.write('原始第一行\n')
    f.write('原始第二行\n')

# === 用 a+ 模式追加内容 ===
print("=== 追加内容 ===")
with open(test_file, 'a+', encoding='utf-8') as f:
    f.write('追加的第三行\n')
    print("追加完成")

    # seek(0) 回到开头，读取全部
    f.seek(0)
    print("\n=== 读取全部内容 ===")
    print(f.read())

# === 演示 a+ 模式下 seek 后写入仍在末尾 ===
print("=== seek后写入仍在末尾 ===")
with open(test_file, 'a+', encoding='utf-8') as f:
    f.seek(0)  # 移到开头
    # 即使 seek 到开头，写入仍然追加到末尾
    f.write('seek(0)后写入仍在末尾\n')

    f.seek(0)
    print(f.read())

# === a+ 打开不存在的文件（会自动创建） ===
print("=== a+打开不存在的文件 ===")
new_file = '__test_at_plus_new.txt'
if os.path.exists(new_file):
    os.remove(new_file)

with open(new_file, 'a+', encoding='utf-8') as f:
    f.write('a+模式自动创建的文件\n')
    f.seek(0)
    print(f.read())

# 清理
os.remove(test_file)
os.remove(new_file)
print("测试文件已清理")
