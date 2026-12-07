"""
第8章 函数进阶 - 练习11：reduce函数
知识点：functools.reduce() 累积计算
"""

from functools import reduce

# 1. 阶乘
print("=== 阶乘 ===")
factorial = reduce(lambda x, y: x * y, range(1, 6))
print(f"5! = {factorial}")

# 2. 列表求积
print("=== 列表求积 ===")
nums = [2, 3, 4, 5]
product = reduce(lambda x, y: x * y, nums)
print(f"{nums} 的乘积 = {product}")

# 3. 数字拼接
print("=== 数字拼接 ===")
digits = [1, 2, 3, 4]
big_num = reduce(lambda x, y: x * 10 + y, digits)
print(f"{digits} 拼接 = {big_num}")

# 4. 求最大值
print("=== 求最大值 ===")
nums2 = [34, 12, 56, 78, 23]
max_val = reduce(lambda x, y: x if x > y else y, nums2)
print(f"{nums2} 的最大值 = {max_val}")
