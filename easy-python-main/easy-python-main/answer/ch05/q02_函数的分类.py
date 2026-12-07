"""
第5章 函数入门 - 练习2：函数的分类（参考答案）
"""

# 内置函数
text = "Python真好玩"
print(f"字符串长度: {len(text)}")

numbers = [38, 12, 99, 7, 56]
print(f"列表最大值: {max(numbers)}")

print(f"绝对值: {abs(-42)}")


# 自定义函数
def say_hello(name):
    """向指定的人打招呼"""
    print(f"你好，{name}！欢迎学Python！")


say_hello("小明")
