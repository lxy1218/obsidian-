"""
第6章 数据容器 - 练习9：列表特点总结
知识点：列表的四大特点——有序、可变、可重复、可嵌套
"""

# 1. 有序性
print("=== 有序性 ===")
ordered = [3, 1, 2]
print(f"原列表: {ordered}，元素顺序保持不变")

# 2. 可变性
print("\n=== 可变性 ===")
pets = ['猫', '狗', '鸟']
print(f"修改前: {pets}")
pets[1] = '仓鼠'
print(f"修改后: {pets}")

# 3. 可重复
print("\n=== 可重复 ===")
dup_list = [1, 1, 2, 2, 3]
print(f"重复列表: {dup_list}，长度为{len(dup_list)}")

# 4. 可嵌套
print("\n=== 可嵌套 ===")
nested = [[1, 2], [3, 4], [5, 6]]
print(f"嵌套列表: {nested}")
print(f"第2个子列表的第1个元素: {nested[1][0]}")
