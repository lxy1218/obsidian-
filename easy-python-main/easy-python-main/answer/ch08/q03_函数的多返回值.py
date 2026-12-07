"""
第8章 函数进阶 - 练习3：函数的多返回值
知识点：函数同时返回多个值（元组解包）
"""

def analyze_scores(scores):
    """分析成绩列表，返回最大值、最小值、平均值"""
    max_val = max(scores)
    min_val = min(scores)
    avg_val = round(sum(scores) / len(scores), 2)
    return max_val, min_val, avg_val

# 测试
scores = [92, 78, 85, 96, 63, 88, 71]
print(f"成绩列表: {scores}")

max_val, min_val, avg_val = analyze_scores(scores)
print(f"最高分: {max_val}")
print(f"最低分: {min_val}")
print(f"平均分: {avg_val}")
