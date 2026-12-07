"""
第8章 函数进阶 - 练习38：函数类型注解
知识点：为函数参数和返回值添加类型注解
"""

from typing import Callable

# 1. 基本函数注解
print("=== 基本函数注解 ===")

def greet(name: str) -> str:
    return f"你好, {name}!"

def add(a: int, b: int) -> int:
    return a + b

def average(nums: list[float]) -> float:
    return sum(nums) / len(nums)

print(f'greet("小明") = {greet("小明")}')
print(f"add(10, 20) = {add(10, 20)}")
print(f"average([1, 2, 3, 4, 5]) = {average([1, 2, 3, 4, 5])}")

# 2. 默认值
print("=== 默认值 ===")

def repeat(text: str, times: int = 3) -> str:
    return text * times

print(f'repeat("哈", 3) = {repeat("哈", 3)}')

# 3. 查看注解
print("=== 查看注解 ===")
print(f"greet 的注解: {greet.__annotations__}")

# 4. 安全除法
print("=== 安全除法 ===")

def safe_divide(a: float, b: float) -> float | str:
    if b == 0:
        return "错误：除数不能为零"
    return a / b

print(f"10 / 3 = {safe_divide(10, 3)}")
print(f"10 / 0 = {safe_divide(10, 0)}")
