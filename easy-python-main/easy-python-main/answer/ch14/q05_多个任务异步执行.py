"""
第14章 协程 - 练习5：多个任务异步执行（参考答案）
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
    print("=== 多个任务异步(并发)执行 ===")
    start = time.time()

    # 用create_task创建任务，立即开始调度
    ta = asyncio.create_task(task_a())
    tb = asyncio.create_task(task_b())
    tc = asyncio.create_task(task_c())

    # await所有任务完成
    await ta
    await tb
    await tc

    total = time.time() - start
    print(f"总耗时: {total:.2f}秒（并发执行，快了一倍！）")


asyncio.run(main())
