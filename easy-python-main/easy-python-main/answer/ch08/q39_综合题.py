"""
第8章 函数进阶 - 练习39：综合题
知识点：装饰器 + 高阶函数 + 闭包 + 推导式综合
"""

import functools

# 1. @log 装饰器
def log(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"开始执行: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"执行完毕: {func.__name__}")
        return result
    return wrapper

# 2. 过滤闭包
def make_filter(min_val, max_val):
    def filter_func(data):
        return [x for x in data if min_val <= x <= max_val]
    return filter_func

# 3. 流水线高阶函数
def pipeline(*funcs):
    def process(data):
        result = data
        for func in funcs:
            result = func(result)
        return result
    return process

# 4. 构建流水线并处理数据
print("=== 数据处理流水线 ===")
data = [12, 45, 3, 67, 28, 91, 5, 38, 72, 15]
print(f"原始数据: {data}")

@log
def process(data):
    # 第一步：过滤
    step1 = make_filter(10, 70)
    filtered = step1(data)
    print(f"第一步 过滤: {filtered}")

    # 第二步：翻倍
    doubled = list(map(lambda x: x * 2, filtered))
    print(f"第二步 翻倍: {doubled}")

    # 第三步：格式化（列表推导式）
    formatted = [f"值:{x}" for x in doubled]
    print(f"第三步 格式化: {formatted}")

    return formatted

result = process(data)
print(f"最终结果: {result}")
