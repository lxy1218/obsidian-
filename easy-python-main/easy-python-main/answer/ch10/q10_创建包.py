"""
第10章 模块与包 - 练习10：创建包
知识点：创建包目录结构，编写 __init__.py

题目描述：
    创建一个 utils 工具包，包含 string_tools 和 math_tools 两个模块。
"""

import os
import sys

# ============================================================
# 自动创建 utils 包的目录结构和文件
# ============================================================
# 在实际开发中，你应该手动创建这些文件。
# 这里用代码创建是为了让答案可以直接运行。
#
# 各文件内容也写在下面的注释中，方便参考：
#
# --- utils/__init__.py ---
# """utils 工具包"""
# from .string_tools import reverse, count_chars, is_palindrome
# from .math_tools import factorial, is_prime, fibonacci
#
# --- utils/string_tools.py ---
# def reverse(s): return s[::-1]
# def count_chars(s): ...
# def is_palindrome(s): return s == s[::-1]
#
# --- utils/math_tools.py ---
# def factorial(n): ...
# def is_prime(n): ...
# def fibonacci(n): ...
# ============================================================

current_dir = os.path.dirname(os.path.abspath(__file__))
utils_dir = os.path.join(current_dir, "utils")
os.makedirs(utils_dir, exist_ok=True)

# --- string_tools.py ---
with open(os.path.join(utils_dir, "string_tools.py"), "w", encoding="utf-8") as f:
    f.write('''"""字符串工具模块"""


def reverse(s):
    """反转字符串"""
    return s[::-1]


def count_chars(s):
    """统计字符串中每个字符出现的次数"""
    result = {}
    for char in s:
        result[char] = result.get(char, 0) + 1
    return result


def is_palindrome(s):
    """判断是否是回文"""
    return s == s[::-1]
''')

# --- math_tools.py ---
with open(os.path.join(utils_dir, "math_tools.py"), "w", encoding="utf-8") as f:
    f.write('''"""数学工具模块"""


def factorial(n):
    """计算阶乘"""
    if n < 0:
        raise ValueError("阶乘不支持负数")
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def is_prime(n):
    """判断是否是素数"""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def fibonacci(n):
    """返回前n个斐波那契数"""
    if n <= 0:
        return []
    fib = [1, 1]
    while len(fib) < n:
        fib.append(fib[-1] + fib[-2])
    return fib[:n]
''')

# --- __init__.py ---
with open(os.path.join(utils_dir, "__init__.py"), "w", encoding="utf-8") as f:
    f.write('''"""utils 工具包 - 统一导出"""

from .string_tools import reverse, count_chars, is_palindrome
from .math_tools import factorial, is_prime, fibonacci

__all__ = [
    "reverse", "count_chars", "is_palindrome",
    "factorial", "is_prime", "fibonacci",
]
''')

print("✅ utils 包创建完成！\n")

# ============================================================
# 导入并测试
# ============================================================
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

from utils import string_tools, math_tools

print("=== 测试 utils 工具包 ===\n")

print("📝 字符串工具:")
print(f'  reverse("hello") = {string_tools.reverse("hello")}')
print(f'  is_palindrome("racecar") = {string_tools.is_palindrome("racecar")}')
print(f'  is_palindrome("hello") = {string_tools.is_palindrome("hello")}')
print(f'  count_chars("hello") = {string_tools.count_chars("hello")}')
print()

print("🔢 数学工具:")
print(f"  factorial(5) = {math_tools.factorial(5)}")
print(f"  is_prime(17) = {math_tools.is_prime(17)}")
print(f"  is_prime(15) = {math_tools.is_prime(15)}")
print(f"  fibonacci(8) = {math_tools.fibonacci(8)}")
