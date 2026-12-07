"""
第8章 函数进阶 - 练习26：全局作用域
知识点：用 globals() 查看全局变量，理解全局作用域
"""

# 1. 定义全局变量
name = "小明"
age = 18

print("=== 全局变量 ===")
print(f"name = {name}")
print(f"age = {age}")

# 2. 用 globals() 筛选自定义全局变量
print("=== 自定义全局变量 ===")
for k, v in globals().items():
    if not k.startswith("_"):
        if k in ("name", "age"):
            print(f"全局变量: {k} = {v}")

# 3. 用 global 修改全局变量
print("=== global 修改全局变量 ===")

def show_global():
    global age
    age = 20
    print(f"函数内修改后 age = {age}")

show_global()
print(f"函数外 age = {age}  ← 确实被修改了")

# 4. 不用 global 的情况
print("=== 不用 global ===")

def try_change_name():
    name = "局部小红"
    print(f"函数内 name = {name}")

try_change_name()
print(f"函数外 name = {name}  ← 没有被修改")
