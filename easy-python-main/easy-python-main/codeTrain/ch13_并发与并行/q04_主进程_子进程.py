"""
第13章 进程与线程 - 练习4：主进程与子进程
知识点：multiprocessing.Process、os.getpid()、os.getppid()

题目描述：
    就像老板(主进程)可以招员工(子进程)干活一样，
    Python可以用multiprocessing模块创建子进程。

    请创建一个子进程，分别在主进程和子进程中打印各自的PID信息。

要求：
    1. 定义一个child_task()函数，在其中打印：
       - "我是子进程"
       - 子进程的PID (os.getpid())
       - 子进程的父进程PID (os.getppid())
    2. 在主进程中打印主进程的PID
    3. 创建子进程并启动
    4. 用join()等待子进程结束
    5. 验证子进程的PPID是否等于主进程的PID

预期输出示例：
    === 主进程与子进程 ===
    【主进程】PID: 12345
    【子进程】PID: 12346, 父进程PID: 12345
    ✅ 验证：子进程的父进程就是主进程！
"""

import os
from multiprocessing import Process

# TODO: 定义 child_task() 函数，打印子进程信息


# TODO: 在 if __name__ == '__main__': 中创建并启动子进程
if __name__ == '__main__':
    pass
    # TODO: 打印主进程PID
    # TODO: 创建子进程
    # TODO: 启动子进程
    # TODO: 等待子进程结束
