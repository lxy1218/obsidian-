"""
第13章 进程与线程 - 练习17：Thread创建线程（参考答案）
"""

import time
import threading


def download(filename, seconds):
    print(f"📥 开始下载: {filename}")
    time.sleep(seconds)
    print(f"✅ {filename} 下载完成！(耗时{seconds}秒)")


start = time.time()
print("=== 多线程下载模拟 ===")

t1 = threading.Thread(target=download, args=("Python教程.pdf", 3))
t2 = threading.Thread(target=download, args=("机器学习.mp4", 5))
t3 = threading.Thread(target=download, args=("数据分析.xlsx", 2))

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

total = time.time() - start
print(f"全部下载完成！总耗时: {total:.2f}秒")
