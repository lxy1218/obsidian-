"""
第3章 Python核心基础 - 练习20：具体转换方式（参考答案）
"""

# 测试int()的各种转换
print("===== int()转换实验 =====")
print(f"int(3.9) = {int(3.9)}        ← 直接截断，不是四舍五入！")
print(f"int(-3.9) = {int(-3.9)}      ← 负数也是向零截断")
print(f'int("100") = {int("100")}    ← 纯数字字符串可以转')
print(f"int(True) = {int(True)}       ← True等于1")
print(f"int(False) = {int(False)}      ← False等于0")
# int("3.14") 会报错：ValueError
# int("hello") 会报错：ValueError
print('int("3.14") → 报错！不能直接转含小数点的字符串')
print('int("hello") → 报错！非数字字符串无法转换')

# 测试float()的各种转换
print("\n===== float()转换实验 =====")
print(f"float(42) = {float(42)}")
print(f'float("3.14") = {float("3.14")}')
print(f'float("100") = {float("100")}')
print(f"float(True) = {float(True)}")
print(f"float(False) = {float(False)}")

# 测试str()的各种转换
print("\n===== str()转换实验 =====")
print(f"str(42) = \"{str(42)}\"")
print(f"str(3.14) = \"{str(3.14)}\"")
print(f"str(True) = \"{str(True)}\"")
print(f"str(None) = \"{str(None)}\"")
print(f"str([1,2,3]) = \"{str([1,2,3])}\"")

# 测试bool()的各种转换
print("\n===== bool()的奥秘 =====")
print("以下值转为布尔都是 False：")
false_values = [0, 0.0, "", None, [], (), {}]
for val in false_values:
    print(f"  bool({str(val):>6}) = {bool(val)}")

print("\n以下值转为布尔都是 True：")
true_values = [1, -1, 0.1, "hello", " ", [0], (0,), {"a": 1}]
for val in true_values:
    print(f"  bool({str(val):>12}) = {bool(val)}")
