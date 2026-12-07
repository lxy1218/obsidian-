"""
第9章 错误与异常 - 练习13：综合题
知识点：异常处理综合运用——安全计算器

题目描述：
    做一个"安全计算器"，完善的异常处理，记录错误日志。
"""

# 计算日志
calc_log = []

# 支持的运算符
OPERATORS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b,
    "**": lambda a, b: a ** b,
}


def safe_calculate(expression):
    """
    安全计算器：解析并计算字符串表达式
    支持: +, -, *, /, **
    """
    try:
        # 解析表达式
        parts = expression.strip().split()
        if len(parts) != 3:
            raise ValueError(f"表达式格式错误，需要'数字 运算符 数字'的格式")

        left_str, operator, right_str = parts

        # 检查运算符
        if operator not in OPERATORS:
            raise ValueError(f'不支持的运算符 "{operator}"')

        # 转换数字
        try:
            left = float(left_str)
            right = float(right_str)
        except ValueError:
            raise ValueError("无法解析表达式，请确保两边是有效的数字")

        # 执行计算
        result = OPERATORS[operator](left, right)

        # 检查结果是否是有效数字（防止 inf）
        if isinstance(result, float) and (result == float('inf') or result == float('-inf')):
            raise OverflowError("结果太大，超出计算范围！")

        # 尝试转换为 float 看是否溢出
        float(result)

        # 成功
        print(f"  {expression} = {result}")
        calc_log.append(f"[成功] {expression} = {result}")
        return result

    except ZeroDivisionError:
        msg = "除数不能为零！"
        print(f"  ❌ {expression} → 错误: {msg}")
        calc_log.append(f"[失败] {expression} → {msg}")
    except OverflowError:
        msg = "结果太大，超出计算范围！"
        print(f"  ❌ {expression} → 错误: {msg}")
        calc_log.append(f"[失败] {expression} → {msg}")
    except ValueError as e:
        print(f"  ❌ {expression} → 错误: {e}")
        calc_log.append(f"[失败] {expression} → {e}")
    except TypeError as e:
        msg = f"类型错误: {e}"
        print(f"  ❌ {expression} → 错误: {msg}")
        calc_log.append(f"[失败] {expression} → {msg}")
    except Exception as e:
        msg = f"未知错误: {type(e).__name__}: {e}"
        print(f"  ❌ {expression} → 错误: {msg}")
        calc_log.append(f"[失败] {expression} → {msg}")
    return None


# ===== 主程序 =====
print("=== 安全计算器 ===\n")

expressions = [
    "10 + 3",
    "10 - 3",
    "10 * 3",
    "10 / 3",
    "10 / 0",
    "2 ** 10",
    "10 ** 10000",
    "abc + 1",
    "10 % 3",
    "5",
]

for expr in expressions:
    safe_calculate(expr)

# 打印日志
print(f"\n{'=' * 50}")
print(f"=== 计算日志（共 {len(calc_log)} 条）===\n")
for log_entry in calc_log:
    print(f"  {log_entry}")
