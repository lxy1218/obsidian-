"""
第10章 模块与包 - 练习6：标准库模块
知识点：math、random、datetime、os 模块的使用

题目描述：
    使用math/random/datetime/os模块各完成一个小任务。
"""

print("=== 标准库模块大展身手 ===\n")

# ==================== 1. math模块 ====================
import math

print("1. math模块 - 勾股定理")
a, b = 3, 4
c = math.hypot(a, b)  # hypot 直接计算斜边，等同于 sqrt(a**2 + b**2)
print(f"   直角边: {a} 和 {b}")
print(f"   斜边长: {c}")
print(f"   验证: sqrt({a}² + {b}²) = sqrt({a**2 + b**2}) = {math.sqrt(a**2 + b**2)}")
print()

# ==================== 2. random模块 ====================
import random

print("2. random模块 - 掷骰子")
random.seed(42)  # 设置种子，让结果可复现
for i in range(1, 6):
    dice = random.randint(1, 6)
    print(f"   第{i}次: 🎲 {dice}")
print()

# ==================== 3. datetime模块 ====================
from datetime import datetime, date

print("3. datetime模块 - 时间计算")
now = datetime.now()
print(f"   当前时间: {now.strftime('%Y-%m-%d %H:%M:%S')}")

new_year = date(2025, 1, 1)
today = date.today()
delta = today - new_year
if delta.days >= 0:
    print(f"   距离2025年元旦已过 {delta.days} 天")
else:
    print(f"   距离2025年元旦还有 {-delta.days} 天")
print()

# ==================== 4. os模块 ====================
import os

print("4. os模块 - 系统信息")
print(f"   当前目录: {os.getcwd()}")
print(f"   操作系统: {os.name}")
print(f"   CPU核心数: {os.cpu_count()}")
# 列出当前目录下的前5个文件
files = os.listdir(".")[:5]
print(f"   当前目录前5个文件: {files}")
