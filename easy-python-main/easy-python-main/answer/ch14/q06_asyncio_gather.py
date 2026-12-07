"""
第14章 协程 - 练习6：asyncio.gather（参考答案）
"""

import asyncio
import time


async def fetch_weather(city):
    print(f"🌤️ 正在查询{city}天气...")
    await asyncio.sleep(1)
    print("🌤️ 天气查询完成！")
    return f"{city}: 晴天 25℃"


async def fetch_news():
    print("📰 正在获取新闻...")
    await asyncio.sleep(2)
    print("📰 新闻获取完成！")
    return "今日头条: Python登顶编程榜"


async def fetch_stock(code):
    print(f"📈 正在查询股票 {code}...")
    await asyncio.sleep(1.5)
    print("📈 股票查询完成！")
    return f"{code}: 涨幅3.5%"


async def main():
    print("=== asyncio.gather 并发查询 ===")
    start = time.time()

    # 用gather同时运行3个任务并收集返回值
    results = await asyncio.gather(
        fetch_weather("北京"),
        fetch_news(),
        fetch_stock("SH600519"),
    )

    total = time.time() - start

    print("\n查询结果：")
    for i, result in enumerate(results, 1):
        print(f"{i}. {result}")
    print(f"总耗时: {total:.2f}秒")


asyncio.run(main())
