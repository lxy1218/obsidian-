"""
第9章 错误与异常 - 练习2：为什么要异常处理
知识点：异常处理的必要性，程序崩溃的后果

题目描述：
    写一个除法计算器，体会没有异常处理时程序崩溃的后果。
"""


def divide(a, b):
    """简单除法——没有任何异常处理"""
    return a / b


print("=== 除法计算器（无异常处理版）===")
print(f"10 ÷ 3 = {divide(10, 3)}")

# 下面这一行会导致程序崩溃，后面的代码全部不会执行！
# 取消注释可以体验崩溃的效果：
# print(f"10 ÷ 0 = {divide(10, 0)}")  # ZeroDivisionError!
# print("这一行永远不会被执行到...")    # 永远不会执行

print("\n" + "=" * 40)
print("如果不处理异常，程序会在出错处直接崩溃！")
print("后面的所有代码都不会执行。")
print("想象一下：银行转账扣款后崩溃，没有加上余额...")
print("=" * 40)

# ===== 有异常处理的版本 =====
print("\n=== 除法计算器（有异常处理版）===")


def safe_divide(a, b):
    """安全除法——有异常处理"""
    try:
        return a / b
    except ZeroDivisionError:
        print("  ⚠️ 除数不能为零！")
        return None
    except TypeError:
        print(f"  ⚠️ 参数类型错误！a={a}({type(a).__name__}), b={b}({type(b).__name__})")
        return None


# 现在所有调用都能正常执行，程序不会崩溃
result1 = safe_divide(10, 3)
print(f"10 ÷ 3 = {result1}")

result2 = safe_divide(10, 0)
print(f"10 ÷ 0 = {result2}")

result3 = safe_divide("10", 2)
print(f"'10' ÷ 2 = {result3}")

print("\n✅ 即使出错，程序也能继续运行！这就是异常处理的价值。")
