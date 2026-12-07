"""
第8章 函数进阶 - 练习31：闭包保存外层变量
知识点：用 __closure__ 验证闭包记住了外层变量
"""

# 1. 幂运算闭包
print("=== 幂运算闭包 ===")

def make_power(exp):
    def power(base):
        return base ** exp
    return power

square = make_power(2)
cube = make_power(3)

print(f"square(5) = {square(5)}")
print(f"cube(5) = {cube(5)}")

# 2. 查看 __closure__
print("=== 查看 __closure__ ===")
print(f"square 的闭包变量个数: {len(square.__closure__)}")
print(f"square 保存的值: {square.__closure__[0].cell_contents}")
print(f"cube 保存的值: {cube.__closure__[0].cell_contents}")

# 3. 多变量闭包
print("=== 多变量闭包 ===")

def make_greeting(prefix, suffix):
    def greet(name):
        return f"{prefix}{name}{suffix}"
    return greet

fancy_greet = make_greeting("【你好 ", "！】")
print(f"结果: {fancy_greet('小明')}")
print(f"闭包变量个数: {len(fancy_greet.__closure__)}")
saved = [cell.cell_contents for cell in fancy_greet.__closure__]
print(f"保存的值: {saved}")
