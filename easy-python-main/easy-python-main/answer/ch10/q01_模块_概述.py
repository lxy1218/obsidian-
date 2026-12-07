"""
第10章 模块与包 - 练习1：模块概述
知识点：什么是模块，模块的作用（代码复用、组织管理）

题目描述：
    将几个工具函数放入一个模块文件，从另一个文件导入使用。
"""

# ============================================================
# 首先，需要在同目录下创建 my_tools.py 文件，内容如下：
# ============================================================
#
# """my_tools.py - 我的工具模块"""
#
# def greet(name):
#     """打招呼"""
#     return f"你好，{name}！"
#
# def add(a, b):
#     """加法"""
#     return a + b
#
# def is_even(n):
#     """判断是否是偶数"""
#     return n % 2 == 0
#
# ============================================================

# 为了让代码可以直接运行，我们在这里动态创建模块文件
import os

# 获取当前文件所在目录
current_dir = os.path.dirname(os.path.abspath(__file__))
module_path = os.path.join(current_dir, "my_tools.py")

# 创建模块文件
if not os.path.exists(module_path):
    with open(module_path, "w", encoding="utf-8") as f:
        f.write('"""my_tools.py - 我的工具模块"""\n\n')
        f.write('def greet(name):\n    """打招呼"""\n    return f"你好，{name}！"\n\n')
        f.write('def add(a, b):\n    """加法"""\n    return a + b\n\n')
        f.write('def is_even(n):\n    """判断是否是偶数"""\n    return n % 2 == 0\n')
    print(f"✅ 已创建模块文件: {module_path}\n")

# 导入自定义模块
import my_tools

print("=== 使用自定义模块 ===")
print(f'my_tools.greet("小明") = {my_tools.greet("小明")}')
print(f"my_tools.add(3, 5) = {my_tools.add(3, 5)}")
print(f"my_tools.is_even(4) = {my_tools.is_even(4)}")
print(f"my_tools.is_even(7) = {my_tools.is_even(7)}")

# 查看模块信息
print(f"\n💡 模块信息：")
print(f"  模块名: {my_tools.__name__}")
print(f"  模块文件: {my_tools.__file__}")
