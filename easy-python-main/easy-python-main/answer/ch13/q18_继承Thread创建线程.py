"""
第13章 进程与线程 - 练习18：继承Thread创建线程（参考答案）
"""

import time
import threading


class TypewriterThread(threading.Thread):
    def __init__(self, name, text, delay=0.3):
        super().__init__()
        self._name = name
        self.text = text
        self.delay = delay

    def run(self):
        for char in self.text:
            print(f"[{self._name}] {char}")
            time.sleep(self.delay)


print("=== 继承Thread创建自定义线程 ===")

t1 = TypewriterThread("打字机1", "人生苦短", delay=0.4)
t2 = TypewriterThread("打字机2", "Hello", delay=0.3)

t1.start()
t2.start()

t1.join()
t2.join()
