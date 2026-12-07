"""
第8章 函数进阶 - 练习35：函数装饰器
知识点：实现 @timer 装饰器统计函数运行时间
"""

import time
import functools

# 1. timer 装饰器
def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"[{func.__name__}] 耗时: {end - start:.4f} 秒")
        return result
    return wrapper

# 2. 装饰函数
@timer
def slow_sum(n):
    """计算 1 到 n 的和"""
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

@timer
def slow_list(n):
    """生成 n 个元素的列表"""
    return [i for i in range(n)]

# 3. 调用
print("=== 计时装饰器 ===")
result = slow_sum(100000)
print(f"结果: {result}")

lst = slow_list(100000)
print(f"列表长度: {len(lst)}")

# 4. 函数信息保留
print("=== 函数信息 ===")
print(f"函数名: {slow_sum.__name__}")
