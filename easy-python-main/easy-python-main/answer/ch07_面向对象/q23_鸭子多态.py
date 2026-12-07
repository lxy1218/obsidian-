"""
第7章 面向对象 - 练习23：鸭子多态
知识点：鸭子类型(Duck Typing)、无需继承的多态

题目描述：
    不用继承，让不同类都实现quack()方法，体验鸭子类型。
"""

class Dog:
    """狗类"""
    def __init__(self, name):
        self.name = name

    def quack(self):
        print(f"{self.name}说: 汪汪汪！")


class Cat:
    """猫类"""
    def __init__(self, name):
        self.name = name

    def quack(self):
        print(f"{self.name}说: 喵喵喵！")


class Duck:
    """鸭子类"""
    def __init__(self, name):
        self.name = name

    def quack(self):
        print(f"{self.name}说: 嘎嘎嘎！")


def make_it_quack(animal):
    """不关心你是什么类，只要你有 quack() 方法就行"""
    animal.quack()


# 创建三种动物（没有任何继承关系）
animals = [
    Dog("旺财"),
    Cat("咪咪"),
    Duck("唐老鸭"),
]

print("=== 鸭子类型：不看身份看能力 ===")
for a in animals:
    make_it_quack(a)

# 验证：它们之间确实没有继承关系
print(f"\nDog 是 Cat 的子类? {issubclass(Dog, Cat)}")
print(f"Cat 是 Duck 的子类? {issubclass(Cat, Duck)}")
print("它们之间没有继承关系，但都能 quack！")

print(f"\n💡 提示：鸭子类型是Python的核心哲学——关注行为而非类型")
