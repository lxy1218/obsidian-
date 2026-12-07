"""
第9章 错误与异常 - 练习8：一个except捕获多种异常
知识点：用元组在一个except中捕获多种异常类型

题目描述：
    用一个except和元组捕获多种异常类型。
"""


def safe_convert(value, target_type):
    """安全类型转换，用一个except捕获多种异常"""
    type_name = target_type.__name__
    try:
        result = target_type(value)
        print(f"  转换 {value!r} → {type_name} : ✅ 成功！结果 = {result}")
        return result
    except (ValueError, TypeError) as e:
        print(f"  转换 {value!r} → {type_name} : ❌ 转换失败！{e}")
        return None


print("=== 安全类型转换器 ===\n")

test_cases = [
    ("123", int),
    ("hello", int),
    ("3.14", float),
    (None, int),
    ([1, 2], str),
    ("abc", float),
]

for value, target_type in test_cases:
    safe_convert(value, target_type)

# 额外演示：对比写法
print("\n" + "=" * 50)
print("💡 两种写法对比：\n")

print("写法一：多个 except（不同处理逻辑时使用）")
print("  except ValueError:")
print('      print("值错误")')
print("  except TypeError:")
print('      print("类型错误")')

print("\n写法二：一个 except + 元组（相同处理逻辑时使用）")
print("  except (ValueError, TypeError) as e:")
print('      print(f"转换失败: {e}")')
print("\n当多种异常需要做同样的处理时，写法二更简洁！")
