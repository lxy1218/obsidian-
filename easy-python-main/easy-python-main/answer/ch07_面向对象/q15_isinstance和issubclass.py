"""
第7章 面向对象 - 练习15：isinstance和issubclass
知识点：isinstance()类型检查、issubclass()继承关系检查

题目描述：
    用isinstance/issubclass验证继承关系。
"""

class Animal:
    """动物父类"""
    def __init__(self, name):
        self.name = name


class Dog(Animal):
    """狗类"""
    pass


class Cat(Animal):
    """猫类"""
    pass


# 创建实例
dog = Dog("旺财")
cat = Cat("咪咪")
animal = Animal("小动物")

# isinstance 检查
print("=== isinstance 检查 ===")
print(f"dog 是 Dog 的实例吗？{isinstance(dog, Dog)}")
print(f"dog 是 Animal 的实例吗？{isinstance(dog, Animal)}")  # True！子类实例也是父类的实例
print(f"dog 是 Cat 的实例吗？{isinstance(dog, Cat)}")
print(f"animal 是 Dog 的实例吗？{isinstance(animal, Dog)}")  # False！父类实例不是子类的实例

# issubclass 检查
print("\n=== issubclass 检查 ===")
print(f"Dog 是 Animal 的子类吗？{issubclass(Dog, Animal)}")
print(f"Cat 是 Animal 的子类吗？{issubclass(Cat, Animal)}")
print(f"Dog 是 Cat 的子类吗？{issubclass(Dog, Cat)}")
print(f"Animal 是 object 的子类吗？{issubclass(Animal, object)}")

# 所有类都是 object 的子类
print("\n=== 万物皆 object ===")
print(f"int 是 object 的子类吗？{issubclass(int, object)}")
print(f"str 是 object 的子类吗？{issubclass(str, object)}")
print(f"list 是 object 的子类吗？{issubclass(list, object)}")
