"""
第8章 函数进阶 - 练习24：局部作用域
知识点：函数内定义的变量，外部无法访问
"""

# 1. 局部变量
print("=== 局部变量 ===")

def calculate():
    result = 100
    print(f"函数内 result = {result}")

calculate()

# 2. 外部访问局部变量
try:
    print(result)
except NameError:
    print("函数外访问 result: NameError! 局部变量在外部不可用")

# 3. locals()
print("=== locals() ===")

def show_local():
    x = 10
    print(f"局部变量: {locals()}")

show_local()

# 4. 同名变量互不影响
print("=== 同名变量 ===")
name = "全局小明"
print(f"函数外 name = {name}")

def change_name():
    name = "局部小红"
    print(f"函数内 name = {name}")

change_name()
print(f"函数外 name = {name}  ← 没有被修改")
