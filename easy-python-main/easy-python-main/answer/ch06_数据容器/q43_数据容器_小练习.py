"""
第6章 数据容器 - 练习43：数据容器小练习
知识点：混合嵌套结构提取信息
"""

# 嵌套数据结构
school = {
    "学校名": "Python中学",
    "班级": [
        {
            "班名": "一班",
            "老师": "王老师",
            "学生": [
                {"姓名": "张三", "成绩": {"语文": 92, "数学": 88}},
                {"姓名": "李四", "成绩": {"语文": 85, "数学": 95}},
            ]
        },
        {
            "班名": "二班",
            "老师": "刘老师",
            "学生": [
                {"姓名": "王五", "成绩": {"语文": 90, "数学": 82}},
                {"姓名": "赵六", "成绩": {"语文": 78, "数学": 91}},
            ]
        }
    ]
}

# 1. 学校名称
print(f"学校: {school['学校名']}")

# 2. 打印每个班的信息
math_best_name = ""
math_best_score = 0

for cls in school["班级"]:
    print(f"\n=== {cls['班名']} ({cls['老师']}) ===")

    chinese_total = 0
    for stu in cls["学生"]:
        name = stu["姓名"]
        chinese = stu["成绩"]["语文"]
        math = stu["成绩"]["数学"]
        print(f"{name} - 语文:{chinese}, 数学:{math}")

        chinese_total += chinese

        # 3. 找数学最高分
        if math > math_best_score:
            math_best_score = math
            math_best_name = name

    # 5. 计算语文平均分
    avg = chinese_total / len(cls["学生"])
    print(f"{cls['班名']}语文平均分: {avg:.2f}")

# 4. 数学最高分
print(f"\n数学最高分: {math_best_name} ({math_best_score}分)")
