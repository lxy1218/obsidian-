"""
第6章 数据容器 - 练习33：集合数学运算
知识点：交集、并集、差集
"""

# 选课情况
class1 = {"Python", "Java", "数据库", "前端", "算法"}
class2 = {"Python", "C++", "数据库", "网络", "算法"}

print("=== 选课情况 ===")
print(f"一班: {class1}")
print(f"二班: {class2}")

# 交集
print("\n=== 交集（都选了的课）===")
both = class1 & class2
print(both)

# 并集
print("\n=== 并集（所有课程）===")
all_courses = class1 | class2
print(all_courses)

# 差集
print("\n=== 差集（一班独有）===")
only_class1 = class1 - class2
print(only_class1)

print("\n=== 差集（二班独有）===")
only_class2 = class2 - class1
print(only_class2)

# 对称差集
print("\n=== 对称差集（只有一个班选的）===")
symmetric = class1 ^ class2
print(symmetric)

# 子集判断
print("\n=== 子集判断 ===")
small = {"Python", "数据库"}
print(f"{small} 是一班的子集: {small.issubset(class1)}")
print(f"一班是 {small} 的超集: {class1.issuperset(small)}")
