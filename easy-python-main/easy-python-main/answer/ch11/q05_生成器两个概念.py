"""
第11章 迭代器vs生成器 - 练习5：生成器两个概念（参考答案）
"""

def fibonacci(max_count):
    """斐波那契数列生成器"""
    a, b = 0, 1
    count = 0
    while count < max_count:
        yield a          # 暂停并返回当前值
        a, b = b, a + b  # 下次从这里继续
        count += 1


# 用 for 循环获取前10个
print("前10个斐波那契数:")
fibs = [str(n) for n in fibonacci(10)]
print(", ".join(fibs))

# 获取前20个
print("\n前20个斐波那契数:")
fibs20 = [str(n) for n in fibonacci(20)]
print(", ".join(fibs20))

# 验证生成器对象的类型
gen = fibonacci(5)
print(f"\n生成器对象类型: {type(gen)}")
print(f"是迭代器吗？ hasattr __next__: {hasattr(gen, '__next__')}")
print(f"是可迭代的吗？ hasattr __iter__: {hasattr(gen, '__iter__')}")

# 手动 next() 体会暂停机制
print("\n=== 手动 next() ===")
gen2 = fibonacci(5)
print(f"第1次next: {next(gen2)}")  # 0
print(f"第2次next: {next(gen2)}")  # 1
print(f"第3次next: {next(gen2)}")  # 1
print(f"第4次next: {next(gen2)}")  # 2
print(f"第5次next: {next(gen2)}")  # 3

try:
    next(gen2)
except StopIteration:
    print("生成器耗尽了！")

# 概念总结
print("""
=== 两个概念 ===
1. 生成器函数：包含yield的函数，调用它不会执行，而是返回生成器对象
2. 生成器对象：调用生成器函数得到的对象，它是一种特殊的迭代器
""")
