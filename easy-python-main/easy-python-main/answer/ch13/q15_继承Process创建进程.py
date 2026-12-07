"""
第13章 进程与线程 - 练习15：继承Process创建进程（参考答案）
"""

import time
from multiprocessing import Process


class CountdownProcess(Process):
    def __init__(self, name, seconds):
        super().__init__()
        self._name = name
        self.seconds = seconds

    def run(self):
        for i in range(self.seconds, 0, -1):
            print(f"⏰ [{self._name}] 剩余: {i}秒")
            time.sleep(1)
        print(f"🔔 [{self._name}] 时间到！")


if __name__ == '__main__':
    print("=== 继承Process创建自定义进程 ===")

    timer_a = CountdownProcess("计时器A", 5)
    timer_b = CountdownProcess("计时器B", 3)

    timer_a.start()
    timer_b.start()

    timer_a.join()
    timer_b.join()
