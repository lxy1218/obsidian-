"""
第13章 进程与线程 - 练习10：守护进程（参考答案）
"""

import time
from multiprocessing import Process


def guard_task():
    for i in range(1, 11):
        print(f"🛡️ 保安巡逻中...({i}/10)")
        time.sleep(1)


def worker_task():
    print("👷 工人开始工作...(需要2秒)")
    time.sleep(2)
    print("👷 工人工作完成！")


if __name__ == '__main__':
    print("=== 守护进程演示 ===")

    guard = Process(target=guard_task)
    guard.daemon = True

    worker = Process(target=worker_task)

    guard.start()
    worker.start()

    worker.join()  # 只等待普通进程

    print("📢 主进程结束，守护进程(保安)自动下班！")
    print("(保安不会巡逻到10次，因为主进程结束了)")
