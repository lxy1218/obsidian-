"""
第14章 协程 - 练习3：await关键字（参考答案）
"""

import asyncio
import time


async def wash_vegetables():
    print("🥬 开始洗菜...")
    await asyncio.sleep(1)
    print("🥬 洗菜完成！")


async def cut_vegetables():
    print("🔪 开始切菜...")
    await asyncio.sleep(1)
    print("🔪 切菜完成！")


async def stir_fry():
    print("🍳 开始炒菜...")
    await asyncio.sleep(2)
    print("🍳 炒菜完成！")


async def plate_up():
    print("🍽️ 开始装盘...")
    await asyncio.sleep(0.5)
    print("🍽️ 装盘完成！")


async def cook():
    print("=== 异步做饭流程 ===")
    start = time.time()

    await wash_vegetables()
    await cut_vegetables()
    await stir_fry()
    await plate_up()

    total = time.time() - start
    print(f"🎉 做饭完成！总耗时: {total:.2f}秒")


asyncio.run(cook())
