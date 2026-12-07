"""
第13章 进程与线程 - 练习3：进程 vs 线程
知识点：os.getpid()、threading.current_thread()

题目描述：
    进程是操作系统分配资源的基本单位，线程是CPU调度的基本单位。
    一个进程可以包含多个线程，就像一个公司(进程)里有多个员工(线程)。

    请用os和threading模块打印当前程序的进程和线程信息。

要求：
    1. 用os.getpid()打印当前进程ID
    2. 用os.getppid()打印父进程ID
    3. 用threading.current_thread()打印当前线程信息
    4. 用threading.current_thread().name打印当前线程名称
    5. 用threading.active_count()打印当前活跃线程数
    6. 用注释总结进程和线程的区别（至少3点）

预期输出示例：
    === 进程与线程信息 ===
    当前进程ID(PID): 12345
    父进程ID(PPID): 12300
    当前线程对象: <_MainThread(MainThread, started 1234567890)>
    当前线程名称: MainThread
    当前活跃线程数: 1

    === 进程 vs 线程 区别 ===
    1. ...
    2. ...
    3. ...
"""

import os
import threading

# TODO: 打印当前进程ID


# TODO: 打印父进程ID


# TODO: 打印当前线程对象


# TODO: 打印当前线程名称


# TODO: 打印当前活跃线程数


# TODO: 用print输出进程和线程的区别总结（至少3点）
