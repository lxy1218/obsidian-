"""
第13章 进程与线程 - 练习20：GIL全局解释器锁
知识点：GIL对CPU密集型任务的影响

题目描述：
    Python的GIL(全局解释器锁)让多线程在CPU密集型任务上"名存实亡"！
    但多进程可以绕过GIL限制。

    请用代码演示：CPU密集型任务下，多线程 vs 多进程的速度对比。

要求：
    1. 定义 cpu_heavy_task(n) 函数：计算从1累加到n的和(用循环)
    2. 分别用以下方式计算 cpu_heavy_task(10_000_000) 两次：
       a. 顺序执行（单线程）
       b. 多线程（2个线程）
       c. 多进程（2个进程）
    3. 记录并对比三种方式的耗时
    4. 分析结果，解释GIL的影响

预期输出示例：
    === GIL对CPU密集型任务的影响 ===
    🐌 顺序执行耗时: 2.50秒
    🧵 多线程执行耗时: 2.80秒（因为GIL，不比顺序快！）
    🚀 多进程执行耗时: 1.30秒（绕过GIL，真正并行！）

    📝 结论：
    - CPU密集型任务用多线程没有加速效果（GIL限制）
    - CPU密集型任务应该用多进程
"""

import time
import threading
from multiprocessing import Process

# TODO: 定义 cpu_heavy_task(n) 函数


if __name__ == '__main__':
    pass
    # TODO: 顺序执行2次cpu_heavy_task

    # TODO: 多线程执行2次cpu_heavy_task

    # TODO: 多进程执行2次cpu_heavy_task

    # TODO: 对比三种方式的耗时
