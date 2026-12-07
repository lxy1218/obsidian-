"""
第5章 函数入门 - 练习21：递归调用（参考答案）
"""


def fibonacci(n):
    """
    递归计算斐波那契数列第n项
    第1项=0, 第2项=1, 之后每项=前两项之和
    """
    if n == 1:
        return 0        # 终止条件1
    elif n == 2:
        return 1        # 终止条件2
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)  # 递归调用


def print_fibonacci(count):
    """打印斐波那契数列前count项"""
    print(f"📊 斐波那契数列前{count}项：")
    for i in range(1, count + 1):
        print(f"第{i}项: {fibonacci(i)}")


# 打印前10项
print_fibonacci(10)


# === 扩展挑战：递归计算阶乘 ===
def factorial(n):
    """
    递归计算 n 的阶乘
    0! = 1, 1! = 1
    n! = n × (n-1)!
    """
    if n <= 1:
        return 1        # 终止条件
    else:
        return n * factorial(n - 1)  # 递归：n × (n-1)!


print(f"\n🔢 阶乘计算：")
print(f"5! = {factorial(5)}")
print(f"10! = {factorial(10)}")
