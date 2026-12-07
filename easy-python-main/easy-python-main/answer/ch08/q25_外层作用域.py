"""
第8章 函数进阶 - 练习25：外层作用域
知识点：嵌套函数中用 nonlocal 修改外层变量
"""

# 1. nonlocal 修改外层变量
print("=== nonlocal 修改外层变量 ===")

def outer():
    count = 0

    def inner():
        nonlocal count
        count += 1
        print(f"count = {count}")

    inner()
    inner()
    inner()

outer()

# 2. 不用 nonlocal 会报错
print("=== 不用 nonlocal ===")

def outer2():
    count = 0

    def inner2():
        count += 1  # 没有 nonlocal，会报错

    try:
        inner2()
    except UnboundLocalError:
        print("UnboundLocalError! 不能直接修改外层变量")

outer2()

# 3. 累加器
print("=== 累加器 ===")

def make_accumulator():
    total = 0

    def add(n):
        nonlocal total
        total += n
        print(f"累加 {n}: 总计 {total}")

    return add

acc = make_accumulator()
acc(10)
acc(20)
acc(5)
