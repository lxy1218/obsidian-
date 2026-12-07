"""
第14章 协程 - 练习6：asyncio.gather
知识点：asyncio.gather()、批量并发、返回值收集

题目描述：
    asyncio.gather()可以同时运行多个协程，并收集所有返回值。
    比create_task更方便——一行代码搞定并发！

    请用asyncio.gather()并发运行多个任务，收集并打印所有返回值。

要求：
    1. 定义3个协程函数，每个都有返回值：
       - fetch_weather(city): 模拟查询天气(1秒)，返回 f"{city}: 晴天 25℃"
       - fetch_news(): 模拟获取新闻(2秒)，返回 "今日头条: Python登顶编程榜"
       - fetch_stock(code): 模拟查股票(1.5秒)，返回 f"{code}: 涨幅3.5%"
    2. 用asyncio.gather()同时运行这3个任务
    3. 接收并打印所有返回值
    4. 记录总耗时

预期输出示例：
    === asyncio.gather 并发查询 ===
    🌤️ 正在查询北京天气...
    📰 正在获取新闻...
    📈 正在查询股票 SH600519...
    🌤️ 天气查询完成！
    📰 新闻获取完成！
    📈 股票查询完成！

    查询结果：
    1. 北京: 晴天 25℃
    2. 今日头条: Python登顶编程榜
    3. SH600519: 涨幅3.5%
    总耗时: 2.00秒
"""

import asyncio
import time

# TODO: 定义 fetch_weather(city) 协程函数


# TODO: 定义 fetch_news() 协程函数


# TODO: 定义 fetch_stock(code) 协程函数


# TODO: 定义 main() 协程，用asyncio.gather()并发运行并收集结果


# TODO: 用asyncio.run()运行
