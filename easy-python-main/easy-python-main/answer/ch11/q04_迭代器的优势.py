"""
第11章 迭代器vs生成器 - 练习4：迭代器的优势（参考答案）
"""

import sys

def format_size(size_bytes):
    """把字节数转换成人类可读的格式"""
    if size_bytes < 1024:
        return f"{size_bytes} 字节"
    elif size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.2f} KB"
    else:
        return f"{size_bytes / (1024 * 1024):.2f} MB"


# 基本对比
print("=== range vs list 内存大PK ===\n")

r = range(1_000_000)
l = list(range(1_000_000))

r_size = sys.getsizeof(r)
l_size = sys.getsizeof(l)

print(f"range(1_000_000)        的内存: {format_size(r_size)}")
print(f"list(range(1_000_000))  的内存: {format_size(l_size)}")
print(f"内存差距: 约 {l_size // r_size} 倍！\n")

# 不同规模对比
print("=== 不同规模的对比实验 ===\n")
sizes = [10, 10_000, 1_000_000, 10_000_000]

print(f"{'数据量':<15} {'range内存':<15} {'list内存':<15} {'倍数':<10}")
print("-" * 55)
for n in sizes:
    r_size = sys.getsizeof(range(n))
    l_size = sys.getsizeof(list(range(n)))
    ratio = l_size / r_size
    print(f"{n:<15,} {format_size(r_size):<15} {format_size(l_size):<15} {ratio:,.0f}倍")

# 总结
print("""
=== 总结 ===
range 对象不管数据多大，内存占用几乎不变（约48字节），
因为它只存储了 start, stop, step 三个数字。
每次迭代时"临时计算"出下一个值，用完就扔掉。

这就是"惰性求值"（Lazy Evaluation）的威力！
迭代器/生成器都具有这种特性，非常适合处理大数据。
""")
