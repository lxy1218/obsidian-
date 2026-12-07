"""
第6章 数据容器 - 练习19：元组特点总结
知识点：元组有序、不可变、可重复
"""

# 1. 有序性验证
print("=== 有序性验证 ===")
fruits = ("苹果", "香蕉", "橙子")
for i in range(len(fruits)):
    print(f"第{i}个水果: {fruits[i]}")

# 2. 不可变性验证
print("\n=== 不可变性验证 ===")
print("尝试修改元组元素...")
try:
    fruits[0] = "西瓜"
except TypeError as e:
    print(f"捕获异常: {e}")
    print("元组确实不可变！")

# 3. 可重复性验证
print("\n=== 可重复性验证 ===")
nums = (1, 2, 2, 3, 3, 3)
print(f"元组: {nums}")
for n in set(nums):
    print(f"元素{n}出现了{nums.count(n)}次")

# 4. 总结
print("\n=== 总结 ===")
print("元组特点：有序、不可变、可重复")
print("适用场景：存储不应被修改的数据，如坐标、配置项")
