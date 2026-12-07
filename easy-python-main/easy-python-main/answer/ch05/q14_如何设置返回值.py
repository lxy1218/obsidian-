"""
第5章 函数入门 - 练习14：如何设置返回值（参考答案）
"""


def calculator(a, b):
    """计算两个数的加减乘除，返回四个结果"""
    add = a + b
    sub = a - b
    mul = a * b
    div = a / b if b != 0 else "除数不能为0"
    return add, sub, mul, div  # 一次返回多个值（元组）


# 用多个变量接收返回值
a, b = 10, 3
jia, jian, cheng, chu = calculator(a, b)

print(f"{a} 和 {b} 的计算结果：")
print(f"  加法: {jia}")
print(f"  减法: {jian}")
print(f"  乘法: {cheng}")
print(f"  除法: {chu:.2f}")

# 也可以直接用一个变量接收（得到元组）
print(f"\n直接接收元组: {calculator(20, 4)}")

# 测试除数为 0
print(f"\n除数为0的情况: {calculator(5, 0)}")
