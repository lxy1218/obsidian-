"""
第8章 函数进阶 - 练习9：filter函数
知识点：filter() 根据条件过滤可迭代对象
"""

# 1. 筛选及格成绩
print("=== 筛选及格成绩 ===")
scores = [92, 55, 78, 43, 88, 61, 37, 95, 50, 72]
passed = list(filter(lambda s: s >= 60, scores))
print(f"全部成绩: {scores}")
print(f"及格成绩: {passed}")

# 2. 筛选长单词
print("=== 筛选长单词 ===")
words = ["hi", "hello", "cat", "Python", "go", "world", "AI"]
long_words = list(filter(lambda w: len(w) > 4, words))
print(f"长度>4的单词: {long_words}")

# 3. 筛选偶数
print("=== 筛选偶数 ===")
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = list(filter(lambda x: x % 2 == 0, nums))
print(f"偶数: {evens}")
