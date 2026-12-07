"""
第10章 模块与包 - 练习16：综合题
知识点：创建完整的工具包项目

题目描述：
    创建一个完整的 toolkit 工具包，包含字符串、数学、日期三个子模块。
"""

import os
import sys
from datetime import date, datetime

# ============================================================
# 创建 toolkit 包的所有文件
# ============================================================
# toolkit/
# ├── __init__.py           # 统一导出
# ├── string_utils.py       # 字符串工具
# ├── math_utils.py         # 数学工具
# └── date_utils.py         # 日期工具
# ============================================================

current_dir = os.path.dirname(os.path.abspath(__file__))
toolkit_dir = os.path.join(current_dir, "toolkit")
os.makedirs(toolkit_dir, exist_ok=True)

# --- string_utils.py ---
with open(os.path.join(toolkit_dir, "string_utils.py"), "w", encoding="utf-8") as f:
    f.write('''"""字符串工具模块"""


def capitalize_words(s):
    """每个单词首字母大写"""
    return s.title()


def snake_to_camel(s):
    """下划线命名转驼峰命名
    hello_world → helloWorld
    """
    parts = s.split("_")
    return parts[0] + "".join(word.capitalize() for word in parts[1:])


def truncate(s, length):
    """截断字符串，超出部分用...代替"""
    if len(s) <= length:
        return s
    return s[:length] + "..."
''')

# --- math_utils.py ---
with open(os.path.join(toolkit_dir, "math_utils.py"), "w", encoding="utf-8") as f:
    f.write('''"""数学工具模块"""


def clamp(value, min_val, max_val):
    """限制数值在 [min_val, max_val] 范围内"""
    return max(min_val, min(value, max_val))


def average(numbers):
    """计算平均值"""
    if not numbers:
        raise ValueError("列表不能为空")
    return sum(numbers) / len(numbers)


def gcd(a, b):
    """求最大公约数（辗转相除法）"""
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a
''')

# --- date_utils.py ---
with open(os.path.join(toolkit_dir, "date_utils.py"), "w", encoding="utf-8") as f:
    f.write('''"""日期工具模块"""

from datetime import date, datetime


def days_between(date1_str, date2_str):
    """计算两个日期之间的天数（格式: YYYY-MM-DD）"""
    d1 = datetime.strptime(date1_str, "%Y-%m-%d").date()
    d2 = datetime.strptime(date2_str, "%Y-%m-%d").date()
    return abs((d2 - d1).days)


def is_weekend(d=None):
    """判断是否是周末（周六=5, 周日=6）"""
    if d is None:
        d = date.today()
    return d.weekday() >= 5


def format_date(d=None, fmt="chinese"):
    """格式化日期
    fmt: "chinese" → 2024年1月15日
         "slash"   → 2024/01/15
         "dash"    → 2024-01-15
    """
    if d is None:
        d = date.today()
    if fmt == "chinese":
        return f"{d.year}年{d.month}月{d.day}日"
    elif fmt == "slash":
        return d.strftime("%Y/%m/%d")
    else:
        return d.strftime("%Y-%m-%d")
''')

# --- __init__.py ---
with open(os.path.join(toolkit_dir, "__init__.py"), "w", encoding="utf-8") as f:
    f.write('''"""
toolkit 工具包
包含: 字符串工具、数学工具、日期工具
"""

from .string_utils import capitalize_words, snake_to_camel, truncate
from .math_utils import clamp, average, gcd
from .date_utils import days_between, is_weekend, format_date

__all__ = [
    # 字符串工具
    "capitalize_words", "snake_to_camel", "truncate",
    # 数学工具
    "clamp", "average", "gcd",
    # 日期工具
    "days_between", "is_weekend", "format_date",
]

__version__ = "1.0.0"
''')

print("✅ toolkit 包创建完成！\n")

# ============================================================
# 主程序：导入并测试所有工具
# ============================================================
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

from toolkit import string_utils, math_utils, date_utils

print("=== 工具包 Toolkit 测试 ===\n")

# ----- 字符串工具 -----
print("📝 字符串工具 (string_utils):")
print(f'  capitalize_words("hello world") = {string_utils.capitalize_words("hello world")}')
print(f'  snake_to_camel("hello_world") = {string_utils.snake_to_camel("hello_world")}')
print(f'  snake_to_camel("my_variable_name") = {string_utils.snake_to_camel("my_variable_name")}')
print(f'  truncate("这是一段很长的文字", 6) = {string_utils.truncate("这是一段很长的文字", 6)}')
print(f'  truncate("短文本", 10) = {string_utils.truncate("短文本", 10)}')
print()

# ----- 数学工具 -----
print("🔢 数学工具 (math_utils):")
print(f"  clamp(15, 0, 10) = {math_utils.clamp(15, 0, 10)}")
print(f"  clamp(-5, 0, 10) = {math_utils.clamp(-5, 0, 10)}")
print(f"  clamp(5, 0, 10) = {math_utils.clamp(5, 0, 10)}")
print(f"  average([1, 2, 3, 4, 5]) = {math_utils.average([1, 2, 3, 4, 5])}")
print(f"  gcd(12, 8) = {math_utils.gcd(12, 8)}")
print(f"  gcd(15, 25) = {math_utils.gcd(15, 25)}")
print()

# ----- 日期工具 -----
print("📅 日期工具 (date_utils):")
print(f'  days_between("2024-01-01", "2024-12-31") = {date_utils.days_between("2024-01-01", "2024-12-31")}')
today = date.today()
weekday_names = ["周一", "周二", "周三", "周四", "周五", "周六", "周日"]
print(f"  今天是{weekday_names[today.weekday()]}，is_weekend() = {date_utils.is_weekend()}")
print(f'  format_date(today, "chinese") = {date_utils.format_date(today, "chinese")}')
print(f'  format_date(today, "slash") = {date_utils.format_date(today, "slash")}')
print()

# ----- 也可以直接从 toolkit 导入 -----
print("=" * 50)
print("💡 也可以直接从 toolkit 包导入函数：")
print("   from toolkit import capitalize_words, clamp, format_date")
from toolkit import capitalize_words, clamp, format_date
print(f'   capitalize_words("python is fun") = {capitalize_words("python is fun")}')
print(f"   clamp(100, 0, 50) = {clamp(100, 0, 50)}")
print(f'   format_date() = {format_date()}')

# 查看包版本
import toolkit
print(f"\n   toolkit 版本: {toolkit.__version__}")
