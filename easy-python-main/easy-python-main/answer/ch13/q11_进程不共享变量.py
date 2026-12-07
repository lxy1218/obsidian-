"""
第13章 进程与线程 - 练习11：进程不共享变量（参考答案）
"""

from multiprocessing import Process

money = 100


def child_modify():
    global money
    money = 999
    print(f"【子进程】我把money改成了999！money = {money}")


if __name__ == '__main__':
    print("=== 进程不共享变量 ===")
    print(f"【主进程】初始money = {money}")

    p = Process(target=child_modify)
    p.start()
    p.join()

    print(f"【主进程】子进程结束后，money = {money}（没变！）")
    print("✅ 结论：进程之间的变量互不影响，内存空间独立！")
