"""
第7章 面向对象 - 练习16：多重继承
知识点：多重继承、Mixin混入类、MRO方法解析顺序

题目描述：
    定义"飞行"和"游泳"混入类，让"鸭子"类同时继承。
"""

class FlyMixin:
    """飞行混入类"""
    def fly(self):
        print(f"{self.name} 在天空飞翔！🦆")


class SwimMixin:
    """游泳混入类"""
    def swim(self):
        print(f"{self.name} 在水里游泳！💦")


class Animal:
    """动物基类"""
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} 正在吃东西...")


class Duck(Animal, FlyMixin, SwimMixin):
    """鸭子类 —— 既能飞又能游"""
    def quack(self):
        print(f"{self.name}: 嘎嘎嘎！")


class Penguin(Animal, SwimMixin):
    """企鹅类 —— 只能游不能飞"""
    pass


# 创建鸭子
duck = Duck("唐老鸭")
print("=== 全能鸭子 ===")
duck.eat()    # 从 Animal 继承
duck.fly()    # 从 FlyMixin 继承
duck.swim()   # 从 SwimMixin 继承
duck.quack()  # 自己的方法

# 创建企鹅
penguin = Penguin("小企鹅")
print("\n=== 企鹅 ===")
penguin.eat()
penguin.swim()
# penguin.fly()  # 企鹅不能飞！会报错

# 查看方法解析顺序(MRO)
print(f"\nDuck 的 MRO: {[c.__name__ for c in Duck.__mro__]}")
