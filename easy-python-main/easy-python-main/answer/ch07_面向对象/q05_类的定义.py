"""
第7章 面向对象 - 练习5：类的定义
知识点：class关键字、__init__方法、self参数

题目描述：
    定义一个"宠物猫"类(Cat)，包含名字、品种、年龄属性。
"""

class Cat:
    """宠物猫类"""
    def __init__(self, name, breed, age):
        """
        初始化猫的属性
        :param name: 名字
        :param breed: 品种
        :param age: 年龄
        """
        self.name = name
        self.breed = breed
        self.age = age


# 创建一只猫
my_cat = Cat("咪咪", "英短蓝猫", 3)

print("=== 我家的猫 ===")
print(f"名字: {my_cat.name}")
print(f"品种: {my_cat.breed}")
print(f"年龄: {my_cat.age}岁")
