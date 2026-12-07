"""
第14章 协程 - 练习5：多个任务异步执行
知识点：asyncio.create_task()、并发执行

题目描述：
    用asyncio.create_task()可以把协程包装成「任务」，
    多个任务可以并发执行，不用等前一个完成！
    这才是协程的真正威力！

    请用create_task让3个任务并发执行，对比与顺序执行的耗时差异。

要求：
    1. 使用和练习4相同的3个协程函数(task_a/b/c)
    2. 定义 main() 协程：
       - 用asyncio.create_task()创建3个任务
       - await所有任务
    3. 记录总耗时（应该≈3秒，取决于最慢的任务）
    4. 对比练习4的6秒，体会并发执行的优势

预期输出示例：
    === 多个任务异步(并发)执行 ===
    ▶️ 任务A开始...(需要2秒)
    ▶️ 任务B开始...(需要3秒)
    ▶️ 任务C开始...(需要1秒)
    ✅ 任务C完成！
    ✅ 任务A完成！
    ✅ 任务B完成！
    总耗时: 3.00秒（并发执行，快了一倍！）
"""

import asyncio
import time

# TODO: 定义 task_a(), task_b(), task_c() 协程函数（同练习4）


# TODO: 定义 main() 协程，用create_task创建3个任务并await


# TODO: 用asyncio.run()运行
