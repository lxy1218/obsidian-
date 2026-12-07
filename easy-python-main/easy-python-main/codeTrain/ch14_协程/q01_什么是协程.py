"""
第14章 协程 - 练习1：什么是协程
知识点：async def、asyncio.run()、协程基础

题目描述：
    协程(Coroutine)是一种"用户态的轻量级线程"。
    用async def定义的函数就是协程函数，调用它不会立即执行，
    需要用asyncio.run()来驱动它。

    请用async def定义你的第一个协程函数并运行它。

要求：
    1. 用async def定义一个 hello_coroutine() 协程函数
       打印 "你好，我是协程！"
       用 await asyncio.sleep(1) 模拟异步等待
       打印 "协程执行完毕！"
    2. 用 asyncio.run(hello_coroutine()) 运行协程
    3. 在注释中解释：为什么不能直接调用 hello_coroutine()？

预期输出示例：
    === 我的第一个协程 ===
    🚀 你好，我是协程！
    (等待1秒...)
    ✅ 协程执行完毕！
"""

import asyncio

# TODO: 用async def定义 hello_coroutine() 协程函数


# TODO: 用asyncio.run()运行协程


# TODO: 在注释中解释为什么不能直接调用协程函数
