"""
第13章 进程与线程 - 练习4：主进程与子进程（参考答案）
"""

import os
from multiprocessing import Process


def child_task():
    print(f"【子进程】PID: {os.getpid()}, 父进程PID: {os.getppid()}")


if __name__ == '__main__':
    print("=== 主进程与子进程 ===")
    print(f"【主进程】PID: {os.getpid()}")

    p = Process(target=child_task)
    p.start()
    p.join()

    print("✅ 验证：子进程的父进程就是主进程！")
