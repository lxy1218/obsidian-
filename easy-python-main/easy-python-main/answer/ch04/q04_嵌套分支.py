"""
第4章 流程控制语句 - 练习4：游戏角色创建（参考答案）
"""

# 选择阵营
faction_choice = input("请选择阵营（1-联盟 / 2-部落）：")

if faction_choice == "1":
    faction = "联盟"
    # 联盟职业选择
    job_choice = input("请选择职业（1-圣骑士 / 2-法师 / 3-猎人）：")
    if job_choice == "1":
        job = "圣骑士"
    elif job_choice == "2":
        job = "法师"
    elif job_choice == "3":
        job = "猎人"
    else:
        print("❌ 无效职业！请重新开始。")
        job = None

elif faction_choice == "2":
    faction = "部落"
    # 部落职业选择
    job_choice = input("请选择职业（1-萨满 / 2-术士 / 3-战士）：")
    if job_choice == "1":
        job = "萨满"
    elif job_choice == "2":
        job = "术士"
    elif job_choice == "3":
        job = "战士"
    else:
        print("❌ 无效职业！请重新开始。")
        job = None

else:
    print("❌ 无效选择！请重新开始。")
    faction = None
    job = None

# 打印角色创建信息
if faction and job:
    print(f"🎮 角色创建成功！阵营：{faction} | 职业：{job}")
