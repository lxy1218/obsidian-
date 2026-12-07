"""
第8章 函数进阶 - 练习18：逻辑判断
知识点：all/any 判断全部/部分条件
"""

# 1. 全部及格
print("=== 全部及格？ ===")
scores = [82, 75, 91, 68, 88]
print(f"成绩: {scores}")
print(f"全部及格: {all(s >= 60 for s in scores)}")

# 2. 有人满分
print("=== 有人满分？ ===")
scores2 = [82, 75, 100, 68, 88]
print(f"成绩: {scores2}")
print(f"有人满分: {any(s == 100 for s in scores2)}")

# 3. 全部正数
print("=== 全部正数？ ===")
nums = [3, 7, -2, 5, 1]
print(f"数字: {nums}")
print(f"全部正数: {all(n > 0 for n in nums)}")

# 4. 表单验证
print("=== 表单验证 ===")
username = "admin"
password = "123456"
age = 25
valid = all([
    len(username) > 0,
    len(password) >= 6,
    age > 0
])
print(f"所有字段都有效: {valid}")
