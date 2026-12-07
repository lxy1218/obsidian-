"""
第8章 函数进阶 - 练习16：数据容器相关
知识点：len/range/enumerate/zip 处理多个列表
"""

# 1. len
print("=== len ===")
print(f"字符串'Hello'的长度: {len('Hello')}")
print(f"列表的长度: {len([1, 2, 3])}")
print(f"字典的长度: {len({'a': 1, 'b': 2})}")

# 2. range 奇数
print("=== range 奇数 ===")
odds = list(range(1, 10, 2))
print(odds)

# 3. enumerate 水果
print("=== enumerate 水果 ===")
fruits = ["苹果", "香蕉", "草莓", "西瓜", "葡萄"]
for i, fruit in enumerate(fruits, start=1):
    print(f"{i}. {fruit}")

# 4. zip 配对
print("=== zip 配对 ===")
names = ["小明", "小红", "小刚"]
scores = [92, 88, 95]
grades = ["A", "B", "A"]
for name, score, grade in zip(names, scores, grades):
    print(f"{name}: {score}分, 等级{grade}")

# 5. zip 创建字典
print("=== zip 创建字典 ===")
keys = ["name", "age", "city"]
values = ["小明", 18, "北京"]
print(dict(zip(keys, values)))
