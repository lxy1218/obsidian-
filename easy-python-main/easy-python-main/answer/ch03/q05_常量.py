"""
第3章 Python核心基础 - 练习5：常量（参考答案）
"""

# 定义常量
PI = 3.14159
G = 9.8

# 计算自由落体距离
print("===== 自由落体实验 =====")
distance_1 = 0.5 * G * 1 ** 2
distance_2 = 0.5 * G * 2 ** 2
distance_3 = 0.5 * G * 3 ** 2
print(f"第1秒下落：{distance_1}米")
print(f"第2秒下落：{distance_2}米")
print(f"第3秒下落：{distance_3}米")

# 计算圆的面积和周长
print("===== 圆的计算 =====")
radius = 5
area = PI * radius ** 2
circumference = 2 * PI * radius
print(f"半径为{radius}的圆，面积：{area}，周长：{circumference}")
