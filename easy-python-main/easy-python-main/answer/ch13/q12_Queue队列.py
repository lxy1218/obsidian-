"""
第13章 进程与线程 - 练习12：Queue队列（参考答案）
"""

import time
from multiprocessing import Process, Queue


def producer(queue):
    for i in range(1, 9):
        print(f"🧑‍🍳 做好了第{i}个包子，放入蒸笼")
        queue.put(f"包子{i}")
        time.sleep(0.5)
    queue.put("stop")


def consumer(queue):
    while True:
        item = queue.get()
        if item == "stop":
            print("😋 收到收工信号，吃饱了！")
            break
        print(f"😋 吃掉了{item}，真香！")
        time.sleep(1)


if __name__ == '__main__':
    print("=== 包子铺 - 生产者消费者模型 ===")

    q = Queue(maxsize=5)

    p_producer = Process(target=producer, args=(q,))
    p_consumer = Process(target=consumer, args=(q,))

    p_producer.start()
    p_consumer.start()

    p_producer.join()
    p_consumer.join()
