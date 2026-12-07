"""
第13章 进程与线程 - 练习9：terminate方法（参考答案）
"""

import time
from multiprocessing import Process


def slow_task():
    for i in range(1, 11):
        print(f"🐌 慢任务进度: {i}/10")
        time.sleep(1)


if __name__ == '__main__':
    print("=== 超时任务控制 ===")

    p = Process(target=slow_task)
    p.start()

    p.join(timeout=3)

    if p.is_alive():
        print("⏰ 3秒到了，子进程还没完成！")
        print("🔪 强制终止子进程！")
        p.terminate()
        p.join()  # 等待进程真正结束

    print(f"子进程是否存活: {p.is_alive()}")
    print(f"子进程退出码: {p.exitcode} (被信号终止)")
