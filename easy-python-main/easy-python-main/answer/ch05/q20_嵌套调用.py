"""
第5章 函数入门 - 练习20：嵌套调用（参考答案）
"""

PI = 3.14159


def circle_area(r):
    """计算圆的面积"""
    return PI * r ** 2


def cylinder_volume(r, h):
    """计算圆柱体积（嵌套调用 circle_area）"""
    base_area = circle_area(r)  # 调用 circle_area 获取底面积
    return base_area * h


def print_cylinder_info(r, h):
    """打印圆柱体的详细信息（嵌套调用 cylinder_volume）"""
    volume = cylinder_volume(r, h)    # 调用 cylinder_volume 获取体积
    area = circle_area(r)             # 调用 circle_area 获取底面积
    print("📐 圆柱体信息：")
    print(f"  底面半径: {r}")
    print(f"  高: {h}")
    print(f"  底面积: {area:.2f}")
    print(f"  体积: {volume:.2f}")
    print()


# 计算两个圆柱
print_cylinder_info(3, 10)  # 圆柱A：半径=3, 高=10
print_cylinder_info(5, 8)   # 圆柱B：半径=5, 高=8
