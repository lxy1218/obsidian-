"""
第13章 进程与线程 - 练习16：进程池
知识点：concurrent.futures.ProcessPoolExecutor、批量任务处理

题目描述：
    有100个数要计算平方，一个一个算太慢了，不如开个"进程工厂"！
    ProcessPoolExecutor就是进程池——预先创建好一批进程，
    任务来了就分配给空闲的进程处理。

    请用ProcessPoolExecutor批量计算数字的平方。

要求：
    1. 定义 compute_square(n) 函数，返回n的平方
       打印 f"计算{n}² = {n**2}，进程ID: {os.getpid()}"
    2. 用ProcessPoolExecutor(max_workers=3)创建进程池
    3. 用executor.map()批量提交1-10的平方计算
    4. 收集并打印所有结果
    5. 对比：顺序计算 vs 进程池计算的耗时

预期输出示例：
    === 进程池批量计算 ===
    计算1² = 1，进程ID: 12346
    计算2² = 4，进程ID: 12347
    计算3² = 9，进程ID: 12348
    计算4² = 16，进程ID: 12346
    ...
    结果: [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
"""

import os
import time
from concurrent.futures import ProcessPoolExecutor

# TODO: 定义 compute_square(n) 函数


if __name__ == '__main__':
    pass
    # TODO: 用ProcessPoolExecutor批量计算1-10的平方
    # TODO: 收集并打印结果
