"""
第5章 函数入门 - 练习13：什么是返回值（参考答案）
"""


def check_odd_even(number):
    """判断一个数是奇数还是偶数，返回对应字符串"""
    if number % 2 == 0:
        return "偶数"
    else:
        return "奇数"


test_numbers = [7, 12, 0, -3]
for num in test_numbers:
    result = check_odd_even(num)
    print(f"{num} 是 {result}")
