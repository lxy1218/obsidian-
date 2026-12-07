"""
第13章 进程与线程 - 练习13：Queue进程通信（参考答案）
"""

import time
from multiprocessing import Process, Queue


def dev_team(queue):
    features = ["登录功能完成", "支付功能完成", "搜索功能完成"]
    for feature in features:
        print(f"📤 [研发部] 发送: {feature}")
        queue.put(feature)
        time.sleep(1)
    queue.put("ALL_DONE")


def test_team(queue):
    while True:
        msg = queue.get()
        if msg == "ALL_DONE":
            print("📥 [测试部] 所有任务测试完毕！")
            break
        print(f"📥 [测试部] 收到: {msg} → 开始测试！")
        time.sleep(0.5)


if __name__ == '__main__':
    print("=== 研发部 ↔ 测试部 消息传递 ===")

    q = Queue()

    p_dev = Process(target=dev_team, args=(q,))
    p_test = Process(target=test_team, args=(q,))

    p_dev.start()
    p_test.start()

    p_dev.join()
    p_test.join()
