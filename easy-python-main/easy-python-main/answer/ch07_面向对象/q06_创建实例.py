"""
第7章 面向对象 - 练习6：创建实例
知识点：批量创建实例、列表存储对象、遍历对象

题目描述：
    创建多只猫实例，存入列表，遍历打印信息。
"""

class Cat:
    """宠物猫类"""
    def __init__(self, name, breed, age):
        self.name = name
        self.breed = breed
        self.age = age


# 创建3只猫
cat1 = Cat("咪咪", "英短蓝猫", 3)
cat2 = Cat("橘子", "中华田园猫", 2)
cat3 = Cat("布丁", "布偶猫", 1)

# 存入列表
cat_list = [cat1, cat2, cat3]

# 遍历打印
print("=== 猫咪花名册 ===")
for i, cat in enumerate(cat_list, 1):
    print(f"第{i}只: {cat.name}, {cat.breed}, {cat.age}岁")

print(f"一共有 {len(cat_list)} 只猫咪 🐱")
