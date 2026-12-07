"""
第8章 函数进阶 - 练习14：类型转换
知识点：int/float/str/list/tuple/set/dict 类型转换
"""

# 1. 字符串转数字
print("=== 字符串转数字 ===")
print(f"'123' → {int('123')} (int)")
print(f"'3.14' → {float('3.14')} (float)")

# 2. 数字转字符串
print("=== 数字转字符串 ===")
print(f"42 → '{str(42)}' (str)")

# 3. 容器互转
print("=== 容器互转 ===")
print(f"列表去重: {set([1, 2, 3, 2, 1])}")
print(f"元组转列表: {list((10, 20, 30))}")
print(f"字符串拆分: {list('hello')}")
print(f"range转列表: {list(range(5))}")

# 4. 二维列表转字典
print("=== 二维列表转字典 ===")
pairs = [("name", "小明"), ("age", 18), ("city", "北京")]
print(dict(pairs))
