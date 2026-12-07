"""
第6章 数据容器 - 练习10：列表小练习
知识点：列表合并、去重、排序
"""

hobbies1 = ["游泳", "跑步", "读书", "画画", "跑步"]
hobbies2 = ["读书", "弹琴", "游泳", "下棋"]
print(f"爱好1: {hobbies1}")
print(f"爱好2: {hobbies2}")

# 合并
merged = hobbies1 + hobbies2
print(f"合并后: {merged}")

# 去重（借助 set）
unique = list(set(merged))
print(f"去重后: {unique}")

# 排序
unique_sorted = sorted(unique)
print(f"排序后: {unique_sorted}")
print(f"共有 {len(unique_sorted)} 种不同的爱好")
