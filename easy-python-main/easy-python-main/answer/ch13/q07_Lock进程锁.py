"""
第13章 进程与线程 - 练习7：Lock进程锁（参考答案）
"""

import time
from multiprocessing import Process, Lock, Value


def sell_tickets(window_name, tickets, lock):
    while True:
        lock.acquire()
        if tickets.value > 0:
            tickets.value -= 1
            print(f"[{window_name}] 卖出1张票，剩余: {tickets.value}张")
            lock.release()
            time.sleep(0.5)
        else:
            print(f"[{window_name}] 票已售罄！")
            lock.release()
            break


if __name__ == '__main__':
    print("=== 火车票抢票系统 ===")

    tickets = Value('i', 5)
    lock = Lock()

    windows = ["窗口A", "窗口B", "窗口C"]
    processes = []

    for name in windows:
        p = Process(target=sell_tickets, args=(name, tickets, lock))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    print("所有票已售完！")
