"""
第12章 文件操作 - 练习20：目录操作（参考答案）
"""

import os
import shutil

test_dir = '__test_dir'

# === 创建目录结构 ===
print("=== 创建目录结构 ===")
os.makedirs(os.path.join(test_dir, 'sub1'), exist_ok=True)
os.makedirs(os.path.join(test_dir, 'sub2'), exist_ok=True)
print(f"创建: {test_dir}/sub1")
print(f"创建: {test_dir}/sub2")

# === 在目录中创建测试文件 ===
# 根目录下的文件
with open(os.path.join(test_dir, 'readme.txt'), 'w', encoding='utf-8') as f:
    f.write('这是一个测试目录\n')

# sub1 下的文件
with open(os.path.join(test_dir, 'sub1', 'data.txt'), 'w', encoding='utf-8') as f:
    f.write('sub1的数据文件\n')

# sub2 下的文件
with open(os.path.join(test_dir, 'sub2', 'notes.txt'), 'w', encoding='utf-8') as f:
    f.write('sub2的笔记文件\n')

# === 列出目录内容 ===
print(f"\n=== 列出目录内容 ===")
print(f"{test_dir} 下的内容:")
items = sorted(os.listdir(test_dir))
for item in items:
    full_path = os.path.join(test_dir, item)
    if os.path.isdir(full_path):
        print(f"  [目录] {item}")
    elif os.path.isfile(full_path):
        print(f"  [文件] {item}")

# === 遍历统计 ===
print(f"\n=== 统计 ===")
file_count = 0
dir_count = 0
for item in items:
    full_path = os.path.join(test_dir, item)
    if os.path.isfile(full_path):
        file_count += 1
    elif os.path.isdir(full_path):
        dir_count += 1
print(f"文件数: {file_count}, 目录数: {dir_count}")

# === os.path.exists 判断 ===
print(f"\n=== 路径判断 ===")
print(f"'{test_dir}' 存在? {os.path.exists(test_dir)}")
print(f"'{test_dir}' 是目录? {os.path.isdir(test_dir)}")
print(f"'{test_dir}/readme.txt' 是文件? {os.path.isfile(os.path.join(test_dir, 'readme.txt'))}")
print(f"'不存在的路径' 存在? {os.path.exists('不存在的路径')}")

# === 重命名演示 ===
print(f"\n=== 重命名 ===")
old_path = os.path.join(test_dir, 'readme.txt')
new_path = os.path.join(test_dir, 'README.txt')
os.rename(old_path, new_path)
print(f"'{old_path}' -> '{new_path}'")

# === 清理所有测试目录和文件 ===
shutil.rmtree(test_dir)
print(f"\n已清理目录: {test_dir}")
print(f"'{test_dir}' 还存在? {os.path.exists(test_dir)}")
