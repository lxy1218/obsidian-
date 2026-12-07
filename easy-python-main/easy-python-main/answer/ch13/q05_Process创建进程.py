"""
第13章 进程与线程 - 练习5：Process创建进程（参考答案）
"""

import time
from multiprocessing import Process


def cook_fish():
    print("🐟 正在做红烧鱼...(需要3秒)")
    time.sleep(3)
    print("🐟 红烧鱼完成！")


def cook_soup():
    print("🍲 正在煲汤...(需要2秒)")
    time.sleep(2)
    print("🍲 煲汤完成！")


if __name__ == '__main__':
    print("=== 两个厨师同时做菜 ===")
    start = time.time()

    p1 = Process(target=cook_fish)
    p2 = Process(target=cook_soup)

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    total = time.time() - start
    print(f"两道菜总耗时: {total:.2f}秒（并发执行！）")
