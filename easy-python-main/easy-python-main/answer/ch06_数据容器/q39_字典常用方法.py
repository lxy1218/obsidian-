"""
第6章 数据容器 - 练习39：字典常用方法
知识点：keys、values、items、get、setdefault、update
"""

scores = {"语文": 92, "数学": 88, "英语": 95}

# 1. keys()
print("=== keys() ===")
print(f"所有科目: {scores.keys()}")

# 2. values()
print("\n=== values() ===")
vals = scores.values()
print(f"所有分数: {vals}")
print(f"最高分: {max(vals)}, 最低分: {min(vals)}, 平均分: {sum(vals)/len(vals):.2f}")

# 3. items()
print("\n=== items() ===")
for subject, score in scores.items():
    print(f"{subject}: {score}分")

# 4. get() vs []
print("\n=== get() vs [] ===")
print(f"get('语文'): {scores.get('语文')}")
print(f"get('物理'): {scores.get('物理')}（不会报错）")
print(f"get('物理', 0): {scores.get('物理', 0)}（返回默认值）")

# 5. setdefault()
print("\n=== setdefault() ===")
result = scores.setdefault("物理", 80)
print(f"setdefault('物理', 80): {result}")
print(f"现在字典: {scores}")

# 6. update()
print("\n=== update() ===")
new_scores = {"化学": 90, "数学": 95}
print(f"合并新成绩: {new_scores}")
scores.update(new_scores)
print(f"更新后: {scores}")

# 7. pop()
print("\n=== pop() ===")
removed = scores.pop("物理")
print(f"pop('物理'): {removed}")
print(f"剩余: {scores}")
