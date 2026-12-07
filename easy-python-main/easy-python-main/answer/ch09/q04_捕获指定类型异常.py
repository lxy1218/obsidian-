"""
第9章 错误与异常 - 练习4：捕获指定类型异常
知识点：分别捕获不同类型的异常，给出针对性的提示

题目描述：
    分别捕获ZeroDivisionError和TypeError，打印不同提示。
"""


def safe_divide(a, b):
    """安全除法，分别处理不同类型的异常"""
    try:
        result = a / b
        print(f"  {a} ÷ {b} = {result:.4f}")
    except ZeroDivisionError:
        print(f"  ⚠️ 除数不能为零！")
    except TypeError:
        # 判断哪个参数类型有问题
        bad_type = type(a).__name__ if not isinstance(a, (int, float)) else type(b).__name__
        print(f"  ⚠️ 参数必须是数字！不能用 {bad_type} 类型做除法")
    except ValueError as e:
        print(f"  ⚠️ 值错误: {e}")


print("=== 安全除法函数 ===")

test_cases = [
    (10, 3, "正常除法"),
    (10, 0, "除以零"),
    ("10", "3", "字符串参数"),
    (10, "abc", "混合类型"),
]

for a, b, desc in test_cases:
    print(f"\n测试: {desc} → safe_divide({a!r}, {b!r})")
    safe_divide(a, b)
