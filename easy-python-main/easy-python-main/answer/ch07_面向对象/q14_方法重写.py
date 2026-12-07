"""
第7章 面向对象 - 练习14：方法重写
知识点：方法重写(Override)、super()调用父类方法

题目描述：
    子类重写父类的speak()方法，实现不同的叫声。
"""

class Animal:
    """动物父类"""
    def __init__(self, name):
        self.name = name

    def speak(self):
        """默认的叫声"""
        print(f"{self.name}: 某种动物在叫...")


class Dog(Animal):
    """狗类"""
    def speak(self):
        """重写：狗的叫声"""
        print(f"{self.name}: 汪汪汪！🐕")


class Cat(Animal):
    """猫类"""
    def speak(self):
        """重写：猫的叫声"""
        print(f"{self.name}: 喵喵喵！🐱")


# 创建不同的动物
animal = Animal("动物")
dog = Dog("旺财")
cat = Cat("咪咪")

print("=== 方法重写 ===")
animal.speak()  # 调用父类的方法
dog.speak()     # 调用子类重写后的方法
cat.speak()     # 调用子类重写后的方法

# 统一处理：传入列表，同一个方法名，不同的行为
print("\n=== 统一调用 ===")
animals = [animal, dog, cat]
for a in animals:
    a.speak()
