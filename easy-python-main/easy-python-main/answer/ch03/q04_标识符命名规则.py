"""
第3章 Python核心基础 - 练习4：标识符命名规则（参考答案）
"""

# my_name → 合法 ✓ 由字母和下划线组成
my_name = "小明"
print(f"my_name = {my_name}")

# 2nd_place → 不合法 ✗ 不能以数字开头
# 2nd_place = "亚军"

# _score → 合法 ✓ 可以用下划线开头
_score = 95
print(f"_score = {_score}")

# class → 不合法 ✗ class是Python关键字
# class = "三年二班"

# user name → 不合法 ✗ 变量名不能包含空格
# user name = "张三"

# myAge → 合法 ✓ 由字母组成（驼峰命名，但Python更推荐下划线命名）
myAge = 20
print(f"myAge = {myAge}")

# MAX_SIZE → 合法 ✓ 大写字母和下划线，通常表示常量
MAX_SIZE = 100
print(f"MAX_SIZE = {MAX_SIZE}")

# $money → 不合法 ✗ 不能包含$符号
# $money = 999

# __init__ → 合法 ✓ 双下划线开头和结尾，是Python特殊用途变量
__init__ = "初始化"
print(f"__init__ = {__init__}")

# for → 不合法 ✗ for是Python关键字
# for = "循环"

# 符合PEP8规范的好变量名
student_count = 42
print(f"student_count = {student_count}")

total_price = 199.99
print(f"total_price = {total_price}")
