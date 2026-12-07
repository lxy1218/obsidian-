"""
第8章 函数进阶 - 练习36：类装饰器
知识点：实现类装饰器记录函数调用次数
"""

# 1. 类装饰器
class CallCounter:
    def __init__(self, func):
        self.func = func
        self.count = 0

    def __call__(self, *args, **kwargs):
        self.count += 1
        print(f"[{self.func.__name__}] 第 {self.count} 次调用")
        return self.func(*args, **kwargs)

# 2. 装饰函数
@CallCounter
def say_hello(name):
    print(f"你好, {name}!")

@CallCounter
def add(a, b):
    return a + b

# 3. 多次调用
print("=== 类装饰器 ===")
say_hello("小明")
say_hello("小红")

result1 = add(10, 20)
print(f"结果: {result1}")
result2 = add(30, 40)
print(f"结果: {result2}")

# 4. 查看调用次数
print("=== 查看调用次数 ===")
print(f"say_hello 被调用了 {say_hello.count} 次")
print(f"add 被调用了 {add.count} 次")
