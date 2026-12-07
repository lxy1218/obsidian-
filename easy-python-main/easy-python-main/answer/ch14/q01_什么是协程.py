"""
第14章 协程 - 练习1：什么是协程（参考答案）
"""

import asyncio


async def hello_coroutine():
    print("=== 我的第一个协程 ===")
    print("🚀 你好，我是协程！")
    await asyncio.sleep(1)
    print("✅ 协程执行完毕！")


# 用asyncio.run()运行协程
asyncio.run(hello_coroutine())

# 解释：为什么不能直接调用 hello_coroutine()？
# 因为async def定义的是协程函数，直接调用hello_coroutine()只会返回
# 一个协程对象，并不会执行函数体中的代码。
# 必须通过asyncio.run()或await来驱动协程才能真正执行。
