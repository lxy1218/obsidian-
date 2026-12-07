"""
第13章 进程与线程 - 练习8：join方法（参考答案）
"""

import time
from multiprocessing import Process


def buy_coffee(name, seconds):
    print(f"☕ {name}出发买咖啡...(需要{seconds}秒)")
    time.sleep(seconds)
    print(f"☕ {name}买咖啡回来了！")


if __name__ == '__main__':
    # 演示不用join
    print("=== 不用join ===")
    p1 = Process(target=buy_coffee, args=("小明", 3))
    p2 = Process(target=buy_coffee, args=("小红", 2))
    p1.start()
    p2.start()
    print("📢 老板：开会啦！（子进程还没完成就开会了）")
    p1.join()
    p2.join()

    print()

    # 演示用join
    print("=== 用join ===")
    p3 = Process(target=buy_coffee, args=("小明", 3))
    p4 = Process(target=buy_coffee, args=("小红", 2))
    p3.start()
    p4.start()
    p3.join()
    p4.join()
    print("📢 老板：人齐了，开会啦！(等大家都回来才开会)")
