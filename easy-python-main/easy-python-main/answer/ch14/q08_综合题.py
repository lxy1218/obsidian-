"""
第14章 协程 - 练习8（综合题）：异步新闻聚合器（参考答案）
"""

import asyncio
import time


async def fetch_tech_news():
    print("🔄 [科技] 正在获取...")
    await asyncio.sleep(2)
    return {
        "source": "科技新闻",
        "articles": [
            "AI大模型突破千亿参数",
            "Python 3.13正式发布",
            "量子计算再获突破",
        ]
    }


async def fetch_sports_news():
    print("🔄 [体育] 正在获取...")
    await asyncio.sleep(1.5)
    return {
        "source": "体育新闻",
        "articles": [
            "中国队勇夺金牌",
            "NBA总决赛精彩对决",
        ]
    }


async def fetch_finance_news():
    print("🔄 [财经] 正在获取...")
    await asyncio.sleep(1)
    return {
        "source": "财经新闻",
        "articles": [
            "A股市场强势反弹",
            "数字人民币试点扩大",
            "新能源板块持续走强",
        ]
    }


async def fetch_entertainment_news():
    print("🔄 [娱乐] 正在获取...")
    await asyncio.sleep(3)
    # 模拟超时异常
    raise TimeoutError("请求超时")


async def fetch_world_news():
    print("🔄 [国际] 正在获取...")
    await asyncio.sleep(2.5)
    return {
        "source": "国际新闻",
        "articles": [
            "联合国气候大会召开",
            "国际空间站新发现",
        ]
    }


async def main():
    print("=== 📰 异步新闻聚合器 ===")
    print("🔄 正在从5个新闻源获取新闻...\n")

    start = time.time()

    # 用gather并发获取所有新闻，return_exceptions=True让异常不中断其他任务
    results = await asyncio.gather(
        fetch_tech_news(),
        fetch_sports_news(),
        fetch_finance_news(),
        fetch_entertainment_news(),
        fetch_world_news(),
        return_exceptions=True,
    )

    print()

    # 处理结果
    success_count = 0
    fail_count = 0
    total_articles = 0
    source_names = ["科技新闻", "体育新闻", "财经新闻", "娱乐新闻", "国际新闻"]

    for i, result in enumerate(results):
        if isinstance(result, Exception):
            print(f"❌ 【{source_names[i]}】获取失败: {result}")
            fail_count += 1
        else:
            print(f"【{result['source']}】")
            for j, article in enumerate(result["articles"], 1):
                print(f"  {j}. {article}")
            total_articles += len(result["articles"])
            success_count += 1
        print()

    total = time.time() - start

    # 汇总
    print("=== 📊 汇总 ===")
    print(f"✅ 成功获取: {success_count}个来源, 共{total_articles}条新闻")
    print(f"❌ 失败: {fail_count}个来源")
    print(f"⏱️ 总耗时: {total:.2f}秒")


asyncio.run(main())
