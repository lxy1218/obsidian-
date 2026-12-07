"""
第13章 进程与线程 - 练习12：Queue队列
知识点：multiprocessing.Queue、生产者-消费者模型

题目描述：
    包子铺的故事：
    - 厨师（生产者）不断做包子放到蒸笼（队列）里
    - 顾客（消费者）不断从蒸笼里取包子吃

    请用Queue实现一个简单的生产者-消费者模型。

要求：
    1. 创建一个Queue(maxsize=5)，最多放5个包子
    2. 定义 producer(queue) 函数（生产者）
       - 循环生产8个包子，每个间隔0.5秒
       - 生产完放入queue，打印"做好了第X个包子"
    3. 定义 consumer(queue) 函数（消费者）
       - 循环从queue取包子，每次间隔1秒
       - 打印"吃掉了第X个包子"
       - 取到"stop"信号时停止
    4. 生产者生产完后放入"stop"信号
    5. 用两个进程分别执行生产者和消费者

预期输出示例：
    === 包子铺 - 生产者消费者模型 ===
    🧑‍🍳 做好了第1个包子，放入蒸笼
    😋 吃掉了第1个包子，真香！
    🧑‍🍳 做好了第2个包子，放入蒸笼
    🧑‍🍳 做好了第3个包子，放入蒸笼
    😋 吃掉了第2个包子，真香！
    ...
    😋 收到收工信号，吃饱了！
"""

import time
from multiprocessing import Process, Queue

# TODO: 定义 producer(queue) 生产者函数


# TODO: 定义 consumer(queue) 消费者函数


if __name__ == '__main__':
    pass
    # TODO: 创建Queue(maxsize=5)
    # TODO: 创建生产者和消费者进程
    # TODO: 启动并等待两个进程
