"""
第6章 数据容器 - 练习36：字典概述
知识点：用字典存储结构化数据
"""

# 用字典存储学生完整信息
student = {
    "姓名": "张三",
    "学号": "2024001",
    "性别": "男",
    "年龄": 18,
    "成绩": {
        "语文": 92,
        "数学": 88,
        "英语": 95
    },
    "联系方式": {
        "手机": "13800138000",
        "邮箱": "zhangsan@school.com"
    }
}

# 格式化打印
print("=" * 10 + " 学生信息卡 " + "=" * 10)
print(f"姓名: {student['姓名']}")
print(f"学号: {student['学号']}")
print(f"性别: {student['性别']}")
print(f"年龄: {student['年龄']}")

print("\n--- 成绩信息 ---")
scores = student["成绩"]
total = 0
for subject, score in scores.items():
    print(f"{subject}: {score}分")
    total += score
avg = total / len(scores)
print(f"总分: {total}分")
print(f"平均分: {avg:.2f}分")

print("\n--- 联系方式 ---")
contact = student["联系方式"]
print(f"手机: {contact['手机']}")
print(f"邮箱: {contact['邮箱']}")
print("=" * 32)
