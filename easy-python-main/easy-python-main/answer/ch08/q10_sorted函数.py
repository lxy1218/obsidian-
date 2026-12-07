"""
第8章 函数进阶 - 练习10：sorted函数
知识点：sorted() 高级排序、key 参数、reverse 参数
"""

students = [
    {"name": "小明", "score": 82, "age": 15},
    {"name": "小红", "score": 95, "age": 14},
    {"name": "小刚", "score": 78, "age": 16},
    {"name": "小美", "score": 95, "age": 13},
    {"name": "小亮", "score": 88, "age": 15},
]

# 1. 按成绩降序
print("=== 按成绩降序 ===")
by_score = sorted(students, key=lambda s: s["score"], reverse=True)
for s in by_score:
    print(f"{s['name']}: {s['score']}分")

# 2. 成绩降序 + 年龄升序（key 返回元组）
print("=== 成绩降序+年龄升序 ===")
by_score_age = sorted(students, key=lambda s: (-s["score"], s["age"]))
for s in by_score_age:
    print(f"{s['name']}: {s['score']}分, {s['age']}岁")

# 3. 忽略大小写排序
print("=== 忽略大小写排序 ===")
names = ["Alice", "bob", "Charlie", "david", "Eve"]
sorted_names = sorted(names, key=lambda n: n.lower())
print(sorted_names)
