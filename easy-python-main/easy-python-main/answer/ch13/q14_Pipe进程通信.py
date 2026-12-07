"""
第13章 进程与线程 - 练习14：Pipe进程通信（参考答案）
"""

import time
from multiprocessing import Process, Pipe


def customer(conn):
    conn.send("你好，我想查一下快递")
    time.sleep(0.5)
    reply = conn.recv()
    print(f"📞 [顾客] 收到客服回复: {reply}")
    conn.send("好的，谢谢！")
    conn.close()


def service(conn):
    msg = conn.recv()
    print(f"📞 [客服] 收到顾客消息: {msg}")
    conn.send("您好，您的快递明天到达")
    time.sleep(0.5)
    reply = conn.recv()
    print(f"📞 [客服] 收到顾客消息: {reply}")
    conn.close()


if __name__ == '__main__':
    print("=== Pipe双向通信 - 客服对话 ===")

    customer_conn, service_conn = Pipe()

    p_customer = Process(target=customer, args=(customer_conn,))
    p_service = Process(target=service, args=(service_conn,))

    p_customer.start()
    p_service.start()

    p_customer.join()
    p_service.join()

    print("通话结束！")
