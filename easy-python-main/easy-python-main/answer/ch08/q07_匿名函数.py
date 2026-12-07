"""
第8章 函数进阶 - 练习7：匿名函数
知识点：lambda 表达式、排序中的 key 参数
"""

# 1. 按字符串长度排序
print("=== 按长度排序 ===")
words = ["Python", "Go", "JavaScript", "C", "Rust", "Java"]
sorted_words = sorted(words, key=lambda w: len(w))
print(sorted_words)

# 2. 按字典某个键排序
print("=== 按成绩排序（降序） ===")
students = [
    {"name": "小明", "score": 92},
    {"name": "小红", "score": 88},
    {"name": "小刚", "score": 95},
    {"name": "小美", "score": 78},
]
sorted_students = sorted(students, key=lambda s: s["score"], reverse=True)
for s in sorted_students:
    print(f"{s['name']}: {s['score']}分")

# 3. lambda 做简单计算
print("=== lambda 计算 ===")
add = lambda x, y: x + y
print(f"3 + 5 = {add(3, 5)}")
