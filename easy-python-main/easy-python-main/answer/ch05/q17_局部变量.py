"""
第5章 函数入门 - 练习17：局部变量（参考答案）
知识点：不同函数中的同名局部变量互不影响
"""

# 在外部定义 x = 0
x = 0
print(f"外部 x = {x}")


# 定义 func_a()：内部 x = 100
def func_a():
    x = 100
    print(f"func_a 中的 x = {x}")


# 定义 func_b()：内部 x = 999
def func_b():
    x = 999
    print(f"func_b 中的 x = {x}")


# 调用函数并验证
func_a()
func_b()
print(f"外部 x 依然是 = {x}（没被函数影响！）")
