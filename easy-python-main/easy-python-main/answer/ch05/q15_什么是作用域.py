"""
第5章 函数入门 - 练习15：什么是作用域（参考答案）
"""

message = "我是全局变量"


def test_scope():
    """测试作用域"""
    secret = "我是局部变量"
    print("--- 函数内部 ---")
    print(f"message = {message}")    # 函数内部可以读取全局变量
    print(f"secret = {secret}")      # 函数内部可以访问自己的局部变量


test_scope()

print("--- 函数外部 ---")
print(f"message = {message}")        # 全局变量在外部也能访问

# 尝试访问函数内部的局部变量
try:
    print(f"secret = {secret}")
except NameError as e:
    print(f"尝试访问 secret → 报错！NameError: {e}")
