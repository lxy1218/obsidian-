"""
第10章 模块与包 - 练习3：创建模块
知识点：创建自己的模块文件

题目描述：
    创建一个my_math.py模块，包含加减乘除四个函数。
"""

# ============================================================
# my_math.py 的内容如下（需要在同目录创建此文件）：
# ============================================================
#
# """my_math.py - 自定义数学模块"""
#
# def add(a, b):
#     """加法"""
#     return a + b
#
# def subtract(a, b):
#     """减法"""
#     return a - b
#
# def multiply(a, b):
#     """乘法"""
#     return a * b
#
# def divide(a, b):
#     """除法（处理除零）"""
#     if b == 0:
#         return "除数不能为零！"
#     return a / b
#
# ============================================================

import os

# 自动创建 my_math.py 模块文件
current_dir = os.path.dirname(os.path.abspath(__file__))
module_path = os.path.join(current_dir, "my_math.py")

if not os.path.exists(module_path):
    with open(module_path, "w", encoding="utf-8") as f:
        f.write('"""my_math.py - 自定义数学模块"""\n\n')
        f.write('def add(a, b):\n    """加法"""\n    return a + b\n\n')
        f.write('def subtract(a, b):\n    """减法"""\n    return a - b\n\n')
        f.write('def multiply(a, b):\n    """乘法"""\n    return a * b\n\n')
        f.write('def divide(a, b):\n    """除法（处理除零）"""\n')
        f.write('    if b == 0:\n        return "除数不能为零！"\n    return a / b\n')
    print(f"✅ 已创建模块文件: my_math.py\n")

# 导入自定义模块
import my_math

print("=== 测试 my_math 模块 ===")
print(f"add(10, 3) = {my_math.add(10, 3)}")
print(f"subtract(10, 3) = {my_math.subtract(10, 3)}")
print(f"multiply(10, 3) = {my_math.multiply(10, 3)}")
print(f"divide(10, 3) = {my_math.divide(10, 3)}")
print(f"divide(10, 0) = {my_math.divide(10, 0)}")

# 查看模块中有哪些内容
print(f"\n💡 my_math 模块中的公开内容:")
for name in dir(my_math):
    if not name.startswith("_"):
        print(f"  - {name}")
