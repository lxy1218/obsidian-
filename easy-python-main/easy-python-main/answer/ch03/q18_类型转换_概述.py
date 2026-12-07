"""
第3章 Python核心基础 - 练习18：类型转换概述（参考答案）
"""

print("===== 类型变形记 =====")

# 整数转其他类型
print("--- 整数 → 其他类型 ---")
num_int = 42
to_str = str(num_int)
to_float = float(num_int)
print(f"{num_int} → 字符串：\"{to_str}\"，类型：{type(to_str)}")
print(f"{num_int} → 浮点数：{to_float}，类型：{type(to_float)}")

# 浮点数转其他类型
print("--- 浮点数 → 其他类型 ---")
num_float = 3.14
to_int = int(num_float)
to_str2 = str(num_float)
print(f"{num_float} → 整数：{to_int}，类型：{type(to_int)}（注意小数部分被截断！）")
print(f"{num_float} → 字符串：\"{to_str2}\"，类型：{type(to_str2)}")

# 字符串转其他类型
print("--- 字符串 → 其他类型 ---")
num_str = "100"
to_int2 = int(num_str)
to_float2 = float(num_str)
print(f"\"{num_str}\" → 整数：{to_int2}，类型：{type(to_int2)}")
print(f"\"{num_str}\" → 浮点数：{to_float2}，类型：{type(to_float2)}")

# 各种值转布尔值
print("--- 各种值 → 布尔值 ---")
print(f"0 → {bool(0)}")
print(f"1 → {bool(1)}")
print(f"\"\" → {bool('')}")
print(f"\"hello\" → {bool('hello')}")
print(f"None → {bool(None)}")
print(f"[] → {bool([])}")
