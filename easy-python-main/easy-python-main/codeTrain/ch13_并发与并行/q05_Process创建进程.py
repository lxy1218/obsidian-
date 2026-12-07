"""
第13章 进程与线程 - 练习5：Process创建进程
知识点：multiprocessing.Process、多进程并发

题目描述：
    一个人做两道菜太慢了，不如叫两个厨师同时做！
    请用multiprocessing.Process创建两个子进程，分别执行不同的任务。

要求：
    1. 定义 cook_fish() 函数：打印"正在做红烧鱼..."，sleep(3)后打印完成
    2. 定义 cook_soup() 函数：打印"正在煲汤..."，sleep(2)后打印完成
    3. 创建两个Process分别执行这两个函数
    4. 同时启动两个进程
    5. 等待两个进程都完成
    6. 记录总耗时，验证是并发执行（总耗时应≈3秒而非5秒）

预期输出示例：
    === 两个厨师同时做菜 ===
    🐟 正在做红烧鱼...(需要3秒)
    🍲 正在煲汤...(需要2秒)
    🍲 煲汤完成！
    🐟 红烧鱼完成！
    两道菜总耗时: 3.05秒（并发执行！）
"""

import time
from multiprocessing import Process

# TODO: 定义 cook_fish() 函数


# TODO: 定义 cook_soup() 函数


if __name__ == '__main__':
    pass
    # TODO: 记录开始时间
    # TODO: 创建两个Process
    # TODO: 启动两个进程
    # TODO: 等待两个进程完成
    # TODO: 打印总耗时
