"""
第7章 面向对象 - 练习13：继承基本语法
知识点：继承、父类、子类、代码复用

题目描述：
    定义Animal父类和Dog/Cat子类，体验继承的代码复用。
"""

class Animal:
    """动物父类"""
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def eat(self):
        print(f"{self.name} 正在吃东西...")

    def sleep(self):
        print(f"{self.name} 正在睡觉 zzZ...")


class Dog(Animal):
    """狗类，继承自 Animal"""
    def __init__(self, name, age, breed):
        super().__init__(name, age)  # 调用父类的 __init__
        self.breed = breed           # 子类独有的属性


class Cat(Animal):
    """猫类，继承自 Animal"""
    def __init__(self, name, age, color):
        super().__init__(name, age)
        self.color = color


# 创建子类实例
dog = Dog("旺财", 3, "金毛")
cat = Cat("咪咪", 2, "白色")

print("=== 继承的力量 ===")
# 子类可以直接使用父类的方法
print(f"{dog.name}({dog.breed})", end=" ")
dog.eat()
dog.sleep()

print(f"{cat.name}({cat.color})", end=" ")
cat.eat()
cat.sleep()

# 子类的属性父类没有
print(f"\n狗的品种: {dog.breed}")
print(f"猫的颜色: {cat.color}")
