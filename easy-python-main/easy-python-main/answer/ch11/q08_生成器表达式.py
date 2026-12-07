"""
第11章 迭代器vs生成器 - 练习8：生成器表达式（参考答案）
"""

import sys

# 列表推导式 vs 生成器表达式
print("=== 列表推导式 vs 生成器表达式 ===\n")

list_comp = [x**2 for x in range(1_000_000)]
gen_expr = (x**2 for x in range(1_000_000))

list_size = sys.getsizeof(list_comp)
gen_size = sys.getsizeof(gen_expr)

print(f"列表推导式内存: {list_size:,} 字节 ≈ {list_size / 1024 / 1024:.2f} MB")
print(f"生成器表达式内存: {gen_size} 字节")
print(f"内存差距: 约 {list_size // gen_size:,} 倍！\n")

# 取前10个对比结果
print("=== 前10个结果对比 ===")
list_first10 = [x**2 for x in range(10)]
gen_first10 = list(x**2 for x in range(10))  # 转成list查看
print(f"列表: {list_first10}")
print(f"生成器: {gen_first10}")
print(f"结果相同: {list_first10 == gen_first10}\n")

# 实际应用：计算偶数的平方和
print("=== 实际应用：偶数平方和 ===")
# 生成器表达式直接传给 sum()，不占额外内存！
even_square_sum = sum(x**2 for x in range(1_000_001) if x % 2 == 0)
print(f"1到100万中所有偶数的平方和: {even_square_sum:,}")

# 语法小技巧
print("\n=== 语法小技巧 ===")
print("列表推导式: [expr for x in iterable]  → 返回列表")
print("生成器表达式: (expr for x in iterable)  → 返回生成器")
print("当作为唯一参数传给函数时，可以省略外层括号：")
print("  sum(x**2 for x in range(10))  ← 不需要双层括号！")

# 更多生成器表达式的用法
print("\n=== 更多用法 ===")
words = ["hello", "world", "python", "generator"]
# 生成器表达式 + join
result = ", ".join(w.upper() for w in words)
print(f"全部大写: {result}")

# 生成器表达式 + any/all
nums = [2, 4, 6, 8, 10]
all_even = all(n % 2 == 0 for n in nums)
print(f"全是偶数？{all_even}")

has_big = any(n > 100 for n in nums)
print(f"有大于100的？{has_big}")
