"""
第13章 进程与线程 - 练习20：GIL全局解释器锁（参考答案）
"""

import time
import threading
from multiprocessing import Process


def cpu_heavy_task(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


def task_wrapper():
    cpu_heavy_task(10_000_000)


if __name__ == '__main__':
    print("=== GIL对CPU密集型任务的影响 ===\n")

    # 顺序执行
    start = time.time()
    cpu_heavy_task(10_000_000)
    cpu_heavy_task(10_000_000)
    seq_time = time.time() - start
    print(f"🐌 顺序执行耗时: {seq_time:.2f}秒")

    # 多线程执行
    start = time.time()
    t1 = threading.Thread(target=task_wrapper)
    t2 = threading.Thread(target=task_wrapper)
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    thread_time = time.time() - start
    print(f"🧵 多线程执行耗时: {thread_time:.2f}秒（因为GIL，不比顺序快！）")

    # 多进程执行
    start = time.time()
    p1 = Process(target=task_wrapper)
    p2 = Process(target=task_wrapper)
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    process_time = time.time() - start
    print(f"🚀 多进程执行耗时: {process_time:.2f}秒（绕过GIL，真正并行！）")

    print("\n📝 结论：")
    print("- CPU密集型任务用多线程没有加速效果（GIL限制）")
    print("- CPU密集型任务应该用多进程")
