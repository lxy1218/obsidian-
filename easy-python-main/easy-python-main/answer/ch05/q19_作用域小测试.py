"""
第5章 函数入门 - 练习19：作用域小测试（参考答案）
"""

# === 片段1 ===
# 预测：函数内 x=20 是局部变量，不影响外部 x=10
# 输出：20 然后 10
print("=== 片段1 ===")
x = 10
def foo():
    x = 20          # 这是局部变量，和外面的 x 无关
    print(x)        # 打印局部的 x → 20
foo()
print(x)            # 打印全局的 x → 10（没被改变）


# === 片段2 ===
# 预测：用了 global，函数内修改的是全局变量
# 输出：20 然后 20
print("=== 片段2 ===")
y = 10
def bar():
    global y        # 声明要修改全局变量 y
    y = 20          # 修改的是全局的 y
    print(y)        # 打印 → 20
bar()
print(y)            # 全局的 y 已被改为 20 → 20


# === 片段3 ===
# 预测：内层函数的 a=2 是内层的局部变量，不影响外层的 a=1
# 输出：inner: 2 然后 outer: 1
print("=== 片段3 ===")
def outer():
    a = 1
    def inner():
        a = 2               # 这是 inner 的局部变量
        print(f"inner: {a}") # → inner: 2
    inner()
    print(f"outer: {a}")     # outer 的 a 没变 → outer: 1
outer()


# === 片段4 ===
# 预测：三次 add() 让 count 变成 3
# 输出：count = 3
print("=== 片段4 ===")
count = 0
def add():
    global count
    count += 1      # 每次调用 +1
def show():
    print(f"count = {count}")  # 读取全局变量（不修改不需要 global）
add()
add()
add()
show()              # → count = 3
