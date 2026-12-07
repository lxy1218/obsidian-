"""
第8章 函数进阶 - 练习8：map函数
知识点：map() 将函数应用到可迭代对象的每个元素
"""

# 1. 摄氏转华氏
print("=== 摄氏转华氏 ===")
celsius = [0, 20, 25, 30, 37, 100]
fahrenheit = list(map(lambda c: c * 9 / 5 + 32, celsius))
print(f"摄氏: {celsius}")
print(f"华氏: {fahrenheit}")

# 2. 转大写
print("=== 转大写 ===")
words = ["hello", "python", "world"]
upper_words = list(map(str.upper, words))
print(upper_words)

# 3. 字符串转整数
print("=== 字符串转整数 ===")
str_nums = ["10", "20", "30", "40", "50"]
int_nums = list(map(int, str_nums))
print(int_nums)
