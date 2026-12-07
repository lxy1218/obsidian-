"""
第11章 迭代器vs生成器 - 练习3：迭代器的应用（参考答案）
"""

class Countdown:
    """倒计时迭代器 - 3, 2, 1... 发射！🚀"""

    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current < 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


# 测试倒计时
print("倒计时开始！")
for num in Countdown(5):
    print(f"{num}...")
print("🚀 发射！\n")

# 也可以用 next() 手动迭代
print("=== 手动迭代方式 ===")
rocket = Countdown(3)
print(next(rocket))  # 3
print(next(rocket))  # 2
print(next(rocket))  # 1
print(next(rocket))  # 0
try:
    next(rocket)
except StopIteration:
    print("🚀 发射！\n")

# 进阶：也可以用list()收集所有倒计时数字
print("=== 收集为列表 ===")
countdown_list = list(Countdown(10))
print(f"倒计时序列: {countdown_list}")
