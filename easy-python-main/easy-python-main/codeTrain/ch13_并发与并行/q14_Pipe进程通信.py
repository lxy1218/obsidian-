"""
第13章 进程与线程 - 练习14：Pipe进程通信
知识点：multiprocessing.Pipe、双向通信

题目描述：
    Pipe就像两个人打电话——双方都能说也能听！
    Pipe()返回两个连接对象(conn1, conn2)，分别给两个进程使用。

    请用Pipe实现两个进程之间的双向通信：模拟"客服对话"。

要求：
    1. 用Pipe()创建一对连接(customer_conn, service_conn)
    2. 定义 customer(conn) 函数（顾客进程）
       - 发送: "你好，我想查一下快递"
       - 接收客服的回复并打印
       - 发送: "好的，谢谢！"
    3. 定义 service(conn) 函数（客服进程）
       - 接收顾客的消息并打印
       - 发送: "您好，您的快递明天到达"
       - 接收顾客的回复并打印
    4. 两个进程分别使用conn的两端

预期输出示例：
    === Pipe双向通信 - 客服对话 ===
    📞 [客服] 收到顾客消息: 你好，我想查一下快递
    📞 [顾客] 收到客服回复: 您好，您的快递明天到达
    📞 [客服] 收到顾客消息: 好的，谢谢！
    通话结束！
"""

import time
from multiprocessing import Process, Pipe

# TODO: 定义 customer(conn) 顾客函数


# TODO: 定义 service(conn) 客服函数


if __name__ == '__main__':
    pass
    # TODO: 创建Pipe
    # TODO: 创建两个进程，分别传入conn的两端
    # TODO: 启动并等待
