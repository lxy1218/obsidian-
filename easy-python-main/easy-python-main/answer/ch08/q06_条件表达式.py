"""
第8章 函数进阶 - 练习6：条件表达式
知识点：三元表达式（条件表达式）简化 if-else
"""

def get_level(score):
    """用嵌套三元表达式判断等级"""
    return ("优秀" if score >= 90 else
            "良好" if score >= 80 else
            "中等" if score >= 70 else
            "及格" if score >= 60 else
            "不及格")

def pass_or_fail(score):
    """一行判断是否通过"""
    return "通过" if score >= 60 else "未通过"

# 测试
scores = [95, 82, 73, 65, 48]
for s in scores:
    print(f"{s}分 → {get_level(s)} → {pass_or_fail(s)}")
