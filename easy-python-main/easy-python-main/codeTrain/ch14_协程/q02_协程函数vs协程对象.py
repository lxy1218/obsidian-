"""
第14章 协程 - 练习2：协程函数 vs 协程对象
知识点：async def、协程函数、协程对象、type()

题目描述：
    async def定义的叫「协程函数」，调用它返回的叫「协程对象」。
    这两个概念容易混淆！

    请分别打印协程函数和协程对象的类型，理解它们的区别。

要求：
    1. 用async def定义一个 greet() 协程函数，打印"你好"
    2. 打印 greet 的type（协程函数本身）
    3. 调用 greet() 得到协程对象，打印它的type
    4. 用asyncio.run()运行协程对象
    5. 在注释中总结：协程函数 vs 协程对象的区别

预期输出示例：
    === 协程函数 vs 协程对象 ===
    greet 的类型: <class 'function'>
    greet() 的类型: <class 'coroutine'>
    你好！
"""

import asyncio

# TODO: 用async def定义 greet() 协程函数


# TODO: 打印 greet 的类型（协程函数）


# TODO: 调用 greet() 得到协程对象，打印类型


# TODO: 用asyncio.run()运行协程对象


# TODO: 在注释中总结协程函数 vs 协程对象的区别
