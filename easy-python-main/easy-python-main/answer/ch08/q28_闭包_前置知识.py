"""
第8章 函数进阶 - 练习28：闭包 - 前置知识
知识点：定义嵌套函数并返回内层函数
"""

# 1. 嵌套函数
print("=== 嵌套函数 ===")

def outer():
    def inner():
        print("我是内层函数")
    inner()

outer()

# 2. 返回函数
print("=== 返回函数 ===")

def get_greeter():
    def greet():
        return "你好呀!"
    return greet

f = get_greeter()
print(f"f 的类型: {type(f)}")
print(f"f() 的结果: {f()}")

# 3. 加法器
print("=== 加法器 ===")

def make_adder(n):
    def add(x):
        return x + n
    return add

add5 = make_adder(5)
add10 = make_adder(10)

print(f"add5(3) = {add5(3)}")
print(f"add10(3) = {add10(3)}")
print(f"add5(100) = {add5(100)}")
