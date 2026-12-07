"""
第13章 进程与线程 - 练习7：Lock进程锁
知识点：multiprocessing.Lock、进程同步、防止资源竞争

题目描述：
    春运抢票！假设只剩5张火车票，有3个窗口（进程）同时卖票。
    如果不加锁，可能出现"超卖"——明明没票了还在卖！

    请用Lock实现一个安全的抢票系统。

要求：
    1. 用multiprocessing.Value创建共享变量tickets=5
    2. 定义 sell_tickets(window_name, tickets, lock) 函数
       - 循环抢票，每次卖一张票，sleep(0.5)模拟售票过程
       - 用lock保护对tickets的读写操作
       - 当票数<=0时停止
    3. 创建3个进程模拟3个售票窗口
    4. 观察加锁后不会出现超卖现象

预期输出示例：
    === 火车票抢票系统 ===
    [窗口A] 卖出1张票，剩余: 4张
    [窗口B] 卖出1张票，剩余: 3张
    [窗口A] 卖出1张票，剩余: 2张
    [窗口C] 卖出1张票，剩余: 1张
    [窗口B] 卖出1张票，剩余: 0张
    [窗口A] 票已售罄！
    [窗口C] 票已售罄！
    所有票已售完！
"""

import time
from multiprocessing import Process, Lock, Value

# TODO: 定义 sell_tickets(window_name, tickets, lock) 函数


if __name__ == '__main__':
    pass
    # TODO: 创建共享变量 tickets = Value('i', 5)
    # TODO: 创建锁 lock = Lock()
    # TODO: 创建3个售票窗口进程
    # TODO: 启动并等待所有进程完成
