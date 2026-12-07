"""
第13章 进程与线程 - 练习13：Queue进程通信
知识点：用Queue在进程之间传递消息

题目描述：
    两个部门之间用"传话筒"(Queue)沟通：
    - 研发部把需求写好放到Queue
    - 测试部从Queue取出需求进行测试

    请用Queue实现两个进程之间的消息传递。

要求：
    1. 创建一个Queue作为消息通道
    2. 定义 dev_team(queue) 函数（研发部）
       依次发送3条消息：["登录功能完成", "支付功能完成", "搜索功能完成"]
       最后发送"ALL_DONE"信号
    3. 定义 test_team(queue) 函数（测试部）
       不断从Queue接收消息并打印
       收到"ALL_DONE"时停止
    4. 用两个进程分别模拟研发部和测试部

预期输出示例：
    === 研发部 ↔ 测试部 消息传递 ===
    📤 [研发部] 发送: 登录功能完成
    📥 [测试部] 收到: 登录功能完成 → 开始测试！
    📤 [研发部] 发送: 支付功能完成
    📥 [测试部] 收到: 支付功能完成 → 开始测试！
    📤 [研发部] 发送: 搜索功能完成
    📥 [测试部] 收到: 搜索功能完成 → 开始测试！
    📥 [测试部] 所有任务测试完毕！
"""

import time
from multiprocessing import Process, Queue

# TODO: 定义 dev_team(queue) 研发部函数


# TODO: 定义 test_team(queue) 测试部函数


if __name__ == '__main__':
    pass
    # TODO: 创建Queue
    # TODO: 创建两个进程
    # TODO: 启动并等待
