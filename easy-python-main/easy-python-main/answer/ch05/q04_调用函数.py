"""
第5章 函数入门 - 练习4：调用函数（参考答案）
"""


def countdown(n):
    """从 n 倒数到 1，然后打印发射"""
    for i in range(n, 0, -1):
        print(f"{i}...")
    print("发射！🚀")


print("=== 3秒倒计时 ===")
countdown(3)

print("\n=== 5秒倒计时 ===")
countdown(5)

print("\n=== 10秒倒计时 ===")
countdown(10)
