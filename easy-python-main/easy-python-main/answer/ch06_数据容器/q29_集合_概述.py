"""
第6章 数据容器 - 练习29：集合概述
知识点：集合去重
"""

# 1. 列表去重
print("=== 列表去重 ===")
nums = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
print(f"原列表: {nums}")
unique_nums = sorted(list(set(nums)))
print(f"去重后: {unique_nums}")
print(f"去掉了 {len(nums) - len(unique_nums)} 个重复元素")

# 2. 字符串去重
print("\n=== 字符串去重 ===")
text = "hello world"
print(f"原字符串: {text}")
unique_chars = set(text)
print(f"不重复字符: {unique_chars}")
print(f"共 {len(unique_chars)} 个不同字符")

# 3. 找共同学生
print("\n=== 找共同学生 ===")
class1 = ["张三", "李四", "王五", "赵六"]
class2 = ["李四", "钱七", "王五", "孙八"]
print(f"一班: {class1}")
print(f"二班: {class2}")
common = set(class1) & set(class2)
print(f"同时在两个班的: {common}")
