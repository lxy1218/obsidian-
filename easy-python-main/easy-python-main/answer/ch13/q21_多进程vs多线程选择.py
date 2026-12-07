"""
第13章 进程与线程 - 练习21：多进程 vs 多线程选择（参考答案）
"""

import time
import threading
from multiprocessing import Process


def cpu_task():
    """CPU密集型任务：大量数学计算"""
    total = 0
    for i in range(5_000_000):
        total += i ** 2


def io_task():
    """IO密集型任务：模拟IO等待"""
    time.sleep(1)


def run_with_threads(task, count=4):
    threads = [threading.Thread(target=task) for _ in range(count)]
    start = time.time()
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return time.time() - start


def run_with_processes(task, count=4):
    processes = [Process(target=task) for _ in range(count)]
    start = time.time()
    for p in processes:
        p.start()
    for p in processes:
        p.join()
    return time.time() - start


if __name__ == '__main__':
    print("=== 多进程 vs 多线程 选择指南 ===\n")

    # CPU密集型任务
    print("📊 CPU密集型任务(计算)：")
    t_cpu_thread = run_with_threads(cpu_task)
    print(f"多线程耗时: {t_cpu_thread:.2f}秒")
    t_cpu_process = run_with_processes(cpu_task)
    print(f"多进程耗时: {t_cpu_process:.2f}秒  ← 👑 胜出！")

    print()

    # IO密集型任务
    print("📊 IO密集型任务(等待)：")
    t_io_thread = run_with_threads(io_task)
    print(f"多线程耗时: {t_io_thread:.2f}秒  ← 👑 胜出！")
    t_io_process = run_with_processes(io_task)
    print(f"多进程耗时: {t_io_process:.2f}秒")

    print("\n📝 选择规则：")
    print("- CPU密集 → 多进程（绕过GIL）")
    print("- IO密集 → 多线程（轻量高效）")
