"""
第13章 进程与线程 - 练习3：进程 vs 线程（参考答案）
"""

import os
import threading

print("=== 进程与线程信息 ===")
print(f"当前进程ID(PID): {os.getpid()}")
print(f"父进程ID(PPID): {os.getppid()}")
print(f"当前线程对象: {threading.current_thread()}")
print(f"当前线程名称: {threading.current_thread().name}")
print(f"当前活跃线程数: {threading.active_count()}")

print("\n=== 进程 vs 线程 区别 ===")
print("1. 进程是资源分配的基本单位，线程是CPU调度的基本单位")
print("2. 进程有独立的内存空间，线程共享所属进程的内存空间")
print("3. 进程创建和切换开销大，线程创建和切换开销小")
print("4. 进程之间互不影响，一个线程崩溃可能导致整个进程崩溃")
