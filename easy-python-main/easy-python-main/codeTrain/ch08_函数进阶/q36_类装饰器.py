"""
第8章 函数进阶 - 练习36：类装饰器
知识点：实现类装饰器记录函数调用次数

题目描述：
    除了用函数实现装饰器，还可以用类来实现。
    类装饰器通过 __init__ 接收函数，__call__ 定义调用行为。

    1. 实现类装饰器 CallCounter：
       - __init__(self, func)：保存 func，初始化 count = 0
       - __call__(self, *args, **kwargs)：
         - count += 1
         - 打印调用次数
         - 调用并返回原函数结果
    2. 用 @CallCounter 装饰以下函数：
       - say_hello(name)：打印问候语
       - add(a, b)：返回 a + b
    3. 多次调用装饰后的函数
    4. 通过 say_hello.count 查看调用次数

预期输出示例：
    === 类装饰器 ===
    [say_hello] 第 1 次调用
    你好, 小明!
    [say_hello] 第 2 次调用
    你好, 小红!
    [add] 第 1 次调用
    结果: 30
    [add] 第 2 次调用
    结果: 70
    === 查看调用次数 ===
    say_hello 被调用了 2 次
    add 被调用了 2 次
"""

# TODO: 你的代码写在这里
