"""
第13章 进程与线程 - 练习6：Process的参数（参考答案）
"""

import multiprocessing
from multiprocessing import Process


def introduce(name, age, hobby="编程"):
    process_name = multiprocessing.current_process().name
    print(f"[{process_name}] 大家好！我叫{name}，今年{age}岁，爱好: {hobby}")


if __name__ == '__main__':
    print("=== Process参数演示 ===")

    p1 = Process(
        target=introduce,
        args=("小明", 18),
        kwargs={"hobby": "打篮球"},
        name="介绍员-1号"
    )
    p2 = Process(
        target=introduce,
        args=("小红", 20),
        name="介绍员-2号"
    )

    p1.start()
    p2.start()
    p1.join()
    p2.join()
