"""
第12章 文件操作 - 练习3：绝对路径（参考答案）
"""

import os

# 获取当前文件名
filename = __file__
print(f"当前文件名: {os.path.basename(filename)}")

# 获取绝对路径
abs_path = os.path.abspath(filename)
print(f"当前文件绝对路径: {abs_path}")

# 获取所在目录
dir_path = os.path.dirname(abs_path)
print(f"当前目录绝对路径: {dir_path}")

# 把 '.' 和 '..' 转为绝对路径
dot_path = os.path.abspath('.')
dotdot_path = os.path.abspath('..')
print(f"'.'的绝对路径: {dot_path}")
print(f"'..'的绝对路径: {dotdot_path}")

# 额外：判断一个路径是否为绝对路径
print(f"\n=== 判断是否为绝对路径 ===")
test_paths = ['hello.py', '/Users/test', '../data', os.path.abspath('.')]
for p in test_paths:
    print(f"'{p}' 是绝对路径? {os.path.isabs(p)}")
