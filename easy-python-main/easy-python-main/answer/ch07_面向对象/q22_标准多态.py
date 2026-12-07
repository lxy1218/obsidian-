"""
第7章 面向对象 - 练习22：标准多态
知识点：继承实现多态、父类引用指向子类对象

题目描述：
    定义Shape父类和子类，用统一函数处理不同子类对象。
"""
import math


class Shape:
    """图形父类"""
    def __init__(self, name):
        self.name = name

    def area(self):
        """计算面积（子类必须重写）"""
        return 0

    def describe(self):
        print(f"{self.name}的面积: {self.area():.2f}")


class Circle(Shape):
    """圆形"""
    def __init__(self, radius):
        super().__init__("圆形")
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


class Rectangle(Shape):
    """矩形"""
    def __init__(self, width, height):
        super().__init__("矩形")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Triangle(Shape):
    """三角形"""
    def __init__(self, base, height):
        super().__init__("三角形")
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height


def print_area(shape):
    """统一的处理函数 —— 不需要知道具体是什么图形"""
    shape.describe()


# 创建不同子类对象
shapes = [
    Circle(5),
    Rectangle(4, 6),
    Triangle(3, 4),
]

print("=== 标准多态（继承实现） ===")
for s in shapes:
    print_area(s)

# 验证继承关系
print()
for s in shapes:
    print(f"{s.name} 是 Shape 吗? {isinstance(s, Shape)}")
