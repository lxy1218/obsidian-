"""
第12章 文件操作 - 练习4：相对路径（参考答案）
"""

import os

# 用 os.path.join() 拼接多级目录
path1 = os.path.join('data', 'input', 'file.txt')
print(f"拼接结果1: {path1}")

# 拼接当前目录和子目录
path2 = os.path.join('.', 'output', 'result.csv')
print(f"拼接结果2: {path2}")

# 拼接父目录
path3 = os.path.join('..', 'config', 'settings.json')
print(f"拼接结果3: {path3}")

# 演示：遇到绝对路径时，前面的部分会被丢弃
path4 = os.path.join('some', 'dir', '/tmp/test.txt')
print(f"绝对路径会截断: {path4}")

# 用 os.path.relpath() 获取相对路径
current = os.path.abspath('.')
parent_sibling = os.path.join(os.path.dirname(os.path.dirname(current)), 'other_dir')
rel = os.path.relpath(parent_sibling, current)
print(f"相对路径: {rel}")

# 额外：os.path.split() 拆分路径
full_path = '/Users/test/project/data/file.txt'
dirname, basename = os.path.split(full_path)
print(f"\n=== 路径拆分 ===")
print(f"完整路径: {full_path}")
print(f"目录部分: {dirname}")
print(f"文件部分: {basename}")

# os.path.splitext() 拆分扩展名
name, ext = os.path.splitext(basename)
print(f"文件名: {name}, 扩展名: {ext}")
