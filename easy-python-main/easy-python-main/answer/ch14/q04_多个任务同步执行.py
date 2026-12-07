"""
第14章 协程 - 练习4：多个任务同步执行（参考答案）
"""

import asyncio
import time


async def task_a():
    print("▶️ 任务A开始...(需要2秒)")
    await asyncio.sleep(2)
    print("✅ 任务A完成！")


async def task_b():
    print("▶️ 任务B开始...(需要3秒)")
    await asyncio.sleep(3)
    print("✅ 任务B完成！")


async def task_c():
    print("▶️ 任务C开始...(需要1秒)")
    await asyncio.sleep(1)
    print("✅ 任务C完成！")


async def main():
    print("=== 多个任务同步(顺序)执行 ===")
    start = time.time()

    await task_a()
    await task_b()
    await task_c()

    total = time.time() - start
    print(f"总耗时: {total:.2f}秒（顺序执行，不是真正的异步！）")


asyncio.run(main())

# 思考：如何让总耗时变成≈3秒？
# 答：用asyncio.create_task()把协程包装成任务，
# 多个任务可以并发执行，总耗时取决于最慢的那个任务（3秒）。
