"""
第13章 进程与线程 - 练习21：多进程 vs 多线程选择
知识点：CPU密集型 vs IO密集型任务的最佳选择

题目描述：
    面试经典问题："什么时候用多进程，什么时候用多线程？"
    答案：CPU密集型用多进程，IO密集型用多线程！

    请分别用多进程和多线程处理CPU密集和IO密集任务，对比耗时。

要求：
    1. 定义 cpu_task() - CPU密集型任务：大量数学计算
    2. 定义 io_task() - IO密集型任务：用time.sleep(1)模拟IO等待
    3. 测试四种组合的耗时：
       a. CPU任务 + 多线程
       b. CPU任务 + 多进程
       c. IO任务 + 多线程
       d. IO任务 + 多进程
    4. 对比结果并总结选择规则

预期输出示例：
    === 多进程 vs 多线程 选择指南 ===

    📊 CPU密集型任务(计算)：
    多线程耗时: 3.20秒
    多进程耗时: 1.65秒  ← 👑 胜出！

    📊 IO密集型任务(等待)：
    多线程耗时: 1.05秒  ← 👑 胜出！
    多进程耗时: 1.10秒

    📝 选择规则：
    - CPU密集 → 多进程（绕过GIL）
    - IO密集 → 多线程（轻量高效）
"""

import time
import threading
from multiprocessing import Process

# TODO: 定义 cpu_task() CPU密集型任务


# TODO: 定义 io_task() IO密集型任务


if __name__ == '__main__':
    pass
    # TODO: 测试CPU任务 + 多线程

    # TODO: 测试CPU任务 + 多进程

    # TODO: 测试IO任务 + 多线程

    # TODO: 测试IO任务 + 多进程

    # TODO: 总结对比
