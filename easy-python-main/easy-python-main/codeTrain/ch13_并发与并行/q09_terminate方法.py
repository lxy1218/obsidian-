"""
第13章 进程与线程 - 练习9：terminate方法
知识点：Process.terminate()、超时控制

题目描述：
    有些任务太慢了怎么办？直接"开除"它！
    terminate()可以强制终止一个进程。

    请创建一个"超时任务"：如果子进程3秒内没完成，就强制终止它。

要求：
    1. 定义 slow_task() 函数，模拟一个需要10秒的慢任务
       每秒打印一次进度
    2. 创建子进程执行slow_task
    3. 主进程等待3秒（用join(timeout=3)）
    4. 如果3秒后子进程还活着(is_alive())，就terminate它
    5. 打印子进程的退出码(exitcode)

预期输出示例：
    === 超时任务控制 ===
    🐌 慢任务进度: 1/10
    🐌 慢任务进度: 2/10
    🐌 慢任务进度: 3/10
    ⏰ 3秒到了，子进程还没完成！
    🔪 强制终止子进程！
    子进程是否存活: False
    子进程退出码: -15 (被信号终止)
"""

import time
from multiprocessing import Process

# TODO: 定义 slow_task() 函数，模拟10秒的慢任务


if __name__ == '__main__':
    pass
    # TODO: 创建并启动子进程
    # TODO: 用join(timeout=3)等待3秒
    # TODO: 如果子进程还活着就terminate
    # TODO: 打印退出码
