"""
第6章 数据容器 - 练习16：元组内置函数
知识点：len/max/min/tuple()
"""

numbers = (45, 78, 12, 99, 33, 67)
print(f"数字元组: {numbers}")

print(f"元素个数: {len(numbers)}")
print(f"最大值: {max(numbers)}")
print(f"最小值: {min(numbers)}")
print(f"总和: {sum(numbers)}")
print(f"列表转元组: {tuple([10, 20, 30])}")
print(f"字符串转元组: {tuple('Hello')}")
print(f"range转元组: {tuple(range(5))}")
