"""
第6章 数据容器 - 练习3：定义列表
知识点：列表的三种创建方式
"""

# 方式一：直接定义
list1 = [1, 2, 3, 4, 5]
print(f"方式一: {list1}")

# 方式二：用 list() 转换
list2 = list(range(1, 6))
print(f"方式二: {list2}")

# 方式三：空列表 + append
list3 = []
for i in range(1, 6):
    list3.append(i)
print(f"方式三: {list3}")

# 验证相等
print(f"三个列表相等: {list1 == list2 == list3}")
