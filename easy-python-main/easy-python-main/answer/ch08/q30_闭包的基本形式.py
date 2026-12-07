"""
第8章 函数进阶 - 练习30：闭包的基本形式
知识点：实现"问候语生成器"闭包
"""

# 1. 问候语生成器
print("=== 问候语生成器 ===")

def make_greeter(greeting):
    def greet(name):
        return f"{greeting}, {name}!"
    return greet

# 2. 创建不同问候器
hello = make_greeter("你好")
hi = make_greeter("嗨")
bye = make_greeter("再见")

# 3. 使用
print(hello("小明"))
print(hi("小红"))
print(bye("小刚"))
print(hello("老师"))

# 4. 乘法器
print("=== 乘法器 ===")

def make_multiplier(factor):
    def multiply(x):
        return x * factor
    return multiply

double = make_multiplier(2)
triple = make_multiplier(3)

print(f"double(5) = {double(5)}")
print(f"triple(5) = {triple(5)}")
print(f"double(100) = {double(100)}")
