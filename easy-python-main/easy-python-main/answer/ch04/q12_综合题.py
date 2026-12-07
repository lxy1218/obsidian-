"""
第4章 流程控制语句 - 练习12：迷你学生成绩管理系统（参考答案）
"""

# 初始化变量
scores = []         # 存储所有成绩
count_a = 0         # A等（90-100）
count_b = 0         # B等（80-89）
count_c = 0         # C等（70-79）
count_d = 0         # D等（60-69）
count_e = 0         # E等（60以下）

print("📝 学生成绩录入系统")
print("请逐个输入学生成绩（输入 -1 结束）：\n")

# 循环录入成绩
student_num = 1
while True:
    score = int(input(f"请输入第 {student_num} 个学生的成绩："))

    # 输入 -1 结束录入
    if score == -1:
        break

    # 输入验证
    if score < 0 or score > 100:
        print("❌ 无效分数！请输入 0~100 之间的整数。")
        continue

    # 记录成绩
    scores.append(score)

    # 等级分类
    if score >= 90:
        count_a += 1
    elif score >= 80:
        count_b += 1
    elif score >= 70:
        count_c += 1
    elif score >= 60:
        count_d += 1
    else:
        count_e += 1

    student_num += 1

# 判断是否有数据
if len(scores) == 0:
    print("\n😅 没有录入任何成绩！")
else:
    # 计算统计数据
    total = len(scores)
    average = sum(scores) / total
    highest = max(scores)
    lowest = min(scores)

    # 打印统计报告
    print(f"\n{'=' * 10} 📊 成绩统计报告 {'=' * 10}")
    print(f"👥 总人数：{total}")
    print(f"📈 平均分：{average:.2f}")
    print(f"🏆 最高分：{highest}")
    print(f"📉 最低分：{lowest}")

    # 等级分布
    print(f"\n--- 等级分布 ---")
    print(f"A等（90-100）：{count_a} 人")
    print(f"B等（80-89） ：{count_b} 人")
    print(f"C等（70-79） ：{count_c} 人")
    print(f"D等（60-69） ：{count_d} 人")
    print(f"E等（60以下）：{count_e} 人")

    # 简易柱状图
    print(f"\n--- 柱状图 ---")
    print(f"A等：{'#' * count_a}")
    print(f"B等：{'#' * count_b}")
    print(f"C等：{'#' * count_c}")
    print(f"D等：{'#' * count_d}")
    print(f"E等：{'#' * count_e}")
    print("=" * 36)
