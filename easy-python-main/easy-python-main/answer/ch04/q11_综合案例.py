"""
第4章 流程控制语句 - 练习11：石头剪刀布（参考答案）
"""

import random

# 选项映射
options = {1: "石头 ✊", 2: "剪刀 ✌️", 3: "布 🖐️"}

# 初始化计分
player_wins = 0
computer_wins = 0
round_num = 0

print("🎮 石头剪刀布 - 三局两胜！\n")

# 游戏主循环：任一方赢够2局则结束
while player_wins < 2 and computer_wins < 2:
    round_num += 1
    print(f"--- 第 {round_num} 轮 ---")

    # 获取用户输入
    player = int(input("请出拳（1-石头 / 2-剪刀 / 3-布）："))

    # 验证输入
    if player not in [1, 2, 3]:
        print("❌ 无效输入，请输入 1、2 或 3！\n")
        round_num -= 1  # 无效输入不计轮次
        continue

    # 电脑随机出拳
    computer = random.randint(1, 3)

    print(f"你出了：{options[player]}")
    print(f"电脑出了：{options[computer]}")

    # 判断胜负
    if player == computer:
        print("🤝 平局！这轮不算。")
        round_num -= 1  # 平局不计轮次
    elif (player == 1 and computer == 2) or \
         (player == 2 and computer == 3) or \
         (player == 3 and computer == 1):
        print("🎉 你赢了这一轮！")
        player_wins += 1
    else:
        print("😢 电脑赢了这一轮！")
        computer_wins += 1

    print(f"当前比分 → 你：{player_wins} / 电脑：{computer_wins}\n")

# 显示最终结果
print("=" * 30)
if player_wins == 2:
    print(f"🏆 最终结果：你赢了！比分 {player_wins}:{computer_wins}")
else:
    print(f"💻 最终结果：电脑赢了！比分 {player_wins}:{computer_wins}")
