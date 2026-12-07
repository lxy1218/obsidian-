"""
第13章 进程与线程 - 练习18：继承Thread创建线程
知识点：通过继承Thread类创建自定义线程

题目描述：
    和继承Process类似，也可以通过继承Thread来创建自定义线程类。
    请创建一个"打字机线程"——逐字打印一段文字。

要求：
    1. 创建 TypewriterThread 类，继承 threading.Thread
    2. __init__中接收参数：text(要打印的文字)、delay(每字间隔秒数)
    3. 重写run()方法，逐字打印文字，每个字之间间隔delay秒
    4. 创建两个打字机线程，同时打印两段不同的文字
    5. 等待两个线程完成

预期输出示例：
    === 继承Thread创建自定义线程 ===
    [打字机1] 人
    [打字机2] H
    [打字机1] 生
    [打字机2] e
    [打字机1] 苦
    [打字机2] l
    [打字机1] 短
    [打字机2] l
    [打字机2] o
    ...
"""

import time
import threading

# TODO: 定义 TypewriterThread 类，继承 threading.Thread
# TODO: 实现 __init__ 方法
# TODO: 重写 run() 方法


# TODO: 创建两个TypewriterThread实例并启动
