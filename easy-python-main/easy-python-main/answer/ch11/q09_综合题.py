"""
第11章 迭代器vs生成器 - 练习9：综合题（参考答案）
"""

def is_prime(n):
    """判断n是否为素数"""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def primes():
    """无限素数生成器 - 永不停歇地产出素数！"""
    yield 2  # 第一个素数
    n = 3
    while True:  # 无限循环！
        if is_prime(n):
            yield n
        n += 2  # 跳过偶数，优化效率


def first_n_primes(n):
    """获取前n个素数"""
    result = []
    gen = primes()
    for _ in range(n):
        result.append(next(gen))
    return result


def primes_below(limit):
    """获取所有小于limit的素数"""
    result = []
    for p in primes():
        if p >= limit:
            break
        result.append(p)
    return result


# ===== 测试 =====

# 1. 前20个素数
print("=== 前20个素数 ===")
first20 = first_n_primes(20)
print(first20)

# 2. 100以内的素数
print("\n=== 100以内的素数 ===")
below100 = primes_below(100)
print(below100)
print(f"100以内共有 {len(below100)} 个素数")

# 3. 前100个素数的和
print("\n=== 前100个素数的和 ===")
first100 = first_n_primes(100)
print(f"前100个素数的和: {sum(first100)}")
print(f"第100个素数是: {first100[-1]}")

# 4. 用生成器表达式的方式（更Pythonic）
print("\n=== 更Pythonic的方式 ===")
# 用 itertools.islice 截取无限生成器
from itertools import islice

# 获取第50到第60个素数
p50_60 = list(islice(primes(), 49, 60))
print(f"第50到第60个素数: {p50_60}")

# 5. 素数的有趣规律
print("\n=== 素数的有趣规律 ===")
# 孪生素数（差为2的素数对）
twin_primes = []
prev = 2
for p in primes():
    if p > 200:
        break
    if p - prev == 2:
        twin_primes.append((prev, p))
    prev = p
print(f"200以内的孪生素数: {twin_primes}")

print("""
=== 总结 ===
无限生成器的威力：
- primes() 永远不会"用完"，因为素数有无限多个
- 调用者按需取用，取多少算多少
- 不会浪费内存存储所有素数
- 这就是"惰性求值"的精髓！
""")
