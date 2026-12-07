"""
第8章 函数进阶 - 练习15：数学相关
知识点：abs/round/pow/divmod/sum/max/min
"""

# 1. abs - 温差绝对值
print("=== 温差绝对值 ===")
temperatures = [(-5, 3), (10, -2), (20, 25)]
for t1, t2 in temperatures:
    print(f"({t1}, {t2}) 的温差: {abs(t1 - t2)}")

# 2. round - 保留小数
print("=== 保留小数 ===")
pi = 3.141592653589793
for n in range(4):
    print(f"保留{n}位: {round(pi, n)}")

# 3. pow - 2的幂
print("=== 2的幂 ===")
powers = [f"2^{i}={pow(2, i)}" for i in range(11)]
print(", ".join(powers))

# 4. divmod - 秒转分秒
print("=== 秒转分秒 ===")
total_seconds = 9527
minutes, seconds = divmod(total_seconds, 60)
print(f"{total_seconds}秒 = {minutes}分{seconds}秒")

# 5. sum/max/min
print("=== 成绩统计 ===")
scores = [92, 78, 85, 96, 63]
print(f"总分: {sum(scores)}, 最高: {max(scores)}, 最低: {min(scores)}")
