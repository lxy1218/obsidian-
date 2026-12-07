"""
第7章 面向对象 - 练习21：何为多态
知识点：多态的概念、同一接口不同实现

题目描述：
    定义统一的draw()接口，不同图形各自实现。
"""

class Circle:
    """圆形"""
    def __init__(self, radius):
        self.radius = radius

    def draw(self):
        print(f"● 画一个圆形：半径={self.radius}")


class Rectangle:
    """矩形"""
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def draw(self):
        print(f"■ 画一个矩形：宽={self.width}, 高={self.height}")


class Triangle:
    """三角形"""
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def draw(self):
        print(f"▲ 画一个三角形：底={self.base}, 高={self.height}")


# 创建不同图形
shapes = [
    Circle(5),
    Rectangle(4, 6),
    Triangle(3, 4),
]

print("=== 多态：同一接口，不同实现 ===")

# 多态的威力：不需要知道具体是什么图形，统一调用 draw()
for shape in shapes:
    shape.draw()

print(f"\n💡 提示：多态让代码更灵活——新增图形只需实现draw()，调用代码无需修改")
