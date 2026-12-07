"""
第9章 错误与异常 - 练习7：获取异常信息
知识点：except ... as e，异常对象的属性和方法

题目描述：
    用as获取异常对象，打印详细的错误信息。
"""


def show_error_details(name, func):
    """执行函数并打印详细的异常信息"""
    print(f"执行: {name}")
    try:
        func()
        print("  ✅ 执行成功，没有异常")
    except Exception as e:
        print(f"  ⚠️ 异常类型: {type(e).__name__}")
        print(f"  ⚠️ 异常消息: {e}")
        print(f"  ⚠️ 异常参数: {e.args}")
    print()


print("=== 获取异常详细信息 ===\n")

# 用 lambda 定义几个会出错的操作
error_cases = [
    ("除以零", lambda: 1 / 0),
    ("无效类型转换", lambda: int("hello")),
    ("列表索引越界", lambda: [1, 2, 3][10]),
    ("字典键不存在", lambda: {"a": 1}["b"]),
    ("字符串与数字相加", lambda: "hello" + 123),
    ("解包数量不对", lambda: exec("a, b = [1, 2, 3]")),
]

for name, func in error_cases:
    show_error_details(name, func)

# 额外演示：异常对象的其他有用属性
print("=" * 40)
print("💡 额外知识：某些异常有特殊属性\n")

try:
    open("不存在.txt")
except FileNotFoundError as e:
    print(f"FileNotFoundError 的特殊属性：")
    print(f"  e.errno    = {e.errno}")
    print(f"  e.filename = {e.filename}")
    print(f"  e.strerror = {e.strerror}")
