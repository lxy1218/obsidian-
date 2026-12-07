"""
第14章 协程 - 练习2：协程函数 vs 协程对象（参考答案）
"""

import asyncio


async def greet():
    print("你好！")


print("=== 协程函数 vs 协程对象 ===")

# 协程函数本身的类型
print(f"greet 的类型: {type(greet)}")

# 调用协程函数得到协程对象
coro = greet()
print(f"greet() 的类型: {type(coro)}")

# 用asyncio.run()运行协程对象
asyncio.run(coro)

# 总结：
# - 协程函数：用async def定义的函数，本质上还是一个function对象
# - 协程对象：调用协程函数后返回的对象，类型是coroutine
# - 协程函数 ≠ 协程对象，就像 "蛋糕配方" ≠ "蛋糕"
# - 协程对象必须通过asyncio.run()或await来驱动执行
