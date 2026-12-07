"""
第8章 函数进阶 - 练习32：闭包注意点
知识点：演示闭包中循环变量陷阱并修复
"""

# 1. 陷阱演示
print("=== 陷阱演示 ===")
print("期望 0, 1, 4，实际得到:")

funcs = []
for i in range(3):
    funcs.append(lambda: i * i)

for idx in range(3):
    print(f"funcs[{idx}]() = {funcs[idx]()}")

# 2. 修复方法一：默认参数
print("=== 修复方法一：默认参数 ===")

funcs = []
for i in range(3):
    funcs.append(lambda i=i: i * i)

for idx in range(3):
    print(f"funcs[{idx}]() = {funcs[idx]()}")

# 3. 修复方法二：工厂函数
print("=== 修复方法二：工厂函数 ===")

def make_func(x):
    return lambda: x * x

funcs = []
for i in range(3):
    funcs.append(make_func(i))

for idx in range(3):
    print(f"funcs[{idx}]() = {funcs[idx]()}")
