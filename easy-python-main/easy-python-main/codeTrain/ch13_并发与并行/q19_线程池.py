"""
第13章 进程与线程 - 练习19：线程池
知识点：concurrent.futures.ThreadPoolExecutor、IO密集型任务

题目描述：
    有10个网页要爬取，一个一个爬太慢了！
    ThreadPoolExecutor线程池专门对付IO密集型任务。

    请用ThreadPoolExecutor批量处理"网页爬取"模拟任务。

要求：
    1. 定义 fetch_url(url) 函数
       用random.uniform(1, 3)模拟不同的网络延迟
       返回 f"{url} 的内容(共xxx字)"
    2. 准备10个模拟URL列表
    3. 用ThreadPoolExecutor(max_workers=4)创建线程池
    4. 用executor.submit()或executor.map()提交所有任务
    5. 收集所有结果并打印
    6. 对比顺序执行 vs 线程池执行的耗时

预期输出示例：
    === 线程池批量爬取 ===
    🔍 正在爬取: https://news.example.com/1
    🔍 正在爬取: https://news.example.com/2
    ...
    ✅ https://news.example.com/3 爬取完成 (耗时1.5秒)
    ...
    线程池总耗时: 5.23秒
    顺序执行预计耗时: 20.15秒
    🚀 加速比: 3.85x
"""

import time
import random
from concurrent.futures import ThreadPoolExecutor, as_completed

# TODO: 定义 fetch_url(url) 函数


# TODO: 准备URL列表


# TODO: 用线程池批量执行


# TODO: 对比耗时
