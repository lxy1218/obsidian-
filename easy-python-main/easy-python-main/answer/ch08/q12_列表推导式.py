"""
第8章 函数进阶 - 练习12：列表推导式
知识点：列表推导式、条件过滤、嵌套推导式
"""

# 1. 平方数列表
squares = [x ** 2 for x in range(1, 11)]
print(f"平方数: {squares}")

# 2. 过滤偶数
evens = [x for x in range(1, 21) if x % 2 == 0]
print(f"偶数: {evens}")

# 3. 嵌套推导式生成坐标对
coords = [(x, y) for x in range(3) for y in range(3)]
print(f"坐标对: {coords}")

# 4. 摄氏转华氏
celsius = [0, 10, 20, 30, 40]
fahrenheit = [c * 9 / 5 + 32 for c in celsius]
print(f"华氏温度: {fahrenheit}")

# 5. 过滤 P 开头的单词
words = ["Python", "Java", "PHP", "Go", "Perl", "Ruby"]
p_words = [w for w in words if w.startswith("P")]
print(f"P开头的单词: {p_words}")
