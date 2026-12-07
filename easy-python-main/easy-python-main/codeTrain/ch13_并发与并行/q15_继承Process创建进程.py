"""
第13章 进程与线程 - 练习15：继承Process创建进程
知识点：通过继承Process类创建自定义进程

题目描述：
    除了用Process(target=...)创建进程，还可以通过继承Process类，
    重写run()方法来创建自定义的进程类。就像定制一个专属机器人！

    请通过继承Process创建一个"倒计时进程"。

要求：
    1. 创建 CountdownProcess 类，继承 multiprocessing.Process
    2. __init__中接收参数：name(名称)、seconds(倒计时秒数)
    3. 重写run()方法，实现倒计时功能
       每秒打印剩余时间，倒计时结束打印"时间到！"
    4. 创建两个倒计时进程（分别5秒和3秒）并同时启动
    5. 等待两个进程完成

预期输出示例：
    === 继承Process创建自定义进程 ===
    ⏰ [计时器A] 剩余: 5秒
    ⏰ [计时器B] 剩余: 3秒
    ⏰ [计时器A] 剩余: 4秒
    ⏰ [计时器B] 剩余: 2秒
    ⏰ [计时器A] 剩余: 3秒
    ⏰ [计时器B] 剩余: 1秒
    🔔 [计时器B] 时间到！
    ⏰ [计时器A] 剩余: 2秒
    ⏰ [计时器A] 剩余: 1秒
    🔔 [计时器A] 时间到！
"""

import time
from multiprocessing import Process

# TODO: 定义 CountdownProcess 类，继承 Process
# TODO: 实现 __init__ 方法
# TODO: 重写 run() 方法


if __name__ == '__main__':
    pass
    # TODO: 创建两个CountdownProcess实例
    # TODO: 启动并等待
