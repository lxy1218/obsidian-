"""
第5章 函数入门 - 练习7：位置参数（参考答案）
"""


def format_date(year, month, day):
    """将年月日格式化为中文日期"""
    print(f"{year:04d}年{month:02d}月{day:02d}日")


print("正确顺序: ", end="")
format_date(2026, 4, 14)

print("错误顺序: ", end="")
format_date(14, 4, 2026)  # 顺序搞错了，结果明显不对！
