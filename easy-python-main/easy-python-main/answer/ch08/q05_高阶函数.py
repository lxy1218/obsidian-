"""
第8章 函数进阶 - 练习5：高阶函数
知识点：函数作为参数传递（高阶函数）
"""

def apply(func, data_list):
    """将 func 应用到 data_list 的每个元素"""
    return [func(x) for x in data_list]

def square(x):
    return x ** 2

def double(x):
    return x * 2

def to_emoji(x):
    return f"{x} 🎉"

# 测试
nums = [1, 2, 3, 4, 5]
print(f"原始数据: {nums}")
print(f"平方: {apply(square, nums)}")
print(f"翻倍: {apply(double, nums)}")
print(f"加特效: {apply(to_emoji, nums)}")
