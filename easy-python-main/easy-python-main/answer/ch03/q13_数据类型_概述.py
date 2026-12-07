"""
第3章 Python核心基础 - 练习13：数据类型概述（参考答案）
"""

# 创建不同类型的变量
print("========== 数据类型大全 ==========")
print(f"{'值':<16}{'类型'}")

# 整数
a = 42
print(f"{str(a):<16}{type(a)}")

# 浮点数
b = 3.14
print(f"{str(b):<16}{type(b)}")

# 字符串
c = "Hello"
print(f"{str(c):<16}{type(c)}")

# 布尔值
d = True
print(f"{str(d):<16}{type(d)}")

# 空值
e = None
print(f"{str(e):<16}{type(e)}")

# 列表
f = [1, 2, 3]
print(f"{str(f):<16}{type(f)}")

# 元组
g = (1, 2, 3)
print(f"{str(g):<16}{type(g)}")

# 字典
h = {"a": 1}
print(f"{str(h):<16}{type(h)}")
