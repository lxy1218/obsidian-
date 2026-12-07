"""
第4章 流程控制语句 - 练习10：抽奖猜数字（参考答案）
"""

import random

# 生成随机数
lucky_number = random.randint(1, 100)

print("🎲 欢迎来到猜数字抽奖！")
print("幸运数字在 1~100 之间，你有 5 次机会（只能猜奇数哦！）\n")

# 有效猜测次数
guess_count = 0
won = False

while guess_count < 5:
    guess = int(input(f"第 {guess_count + 1} 次猜测，请输入一个数字："))

    # 偶数跳过，不消耗机会
    if guess % 2 == 0:
        print("⏭️ 偶数不算！这次不扣机会，请猜奇数！\n")
        continue

    # 有效猜测，消耗一次机会
    guess_count += 1

    if guess == lucky_number:
        print(f"🎉 恭喜你，猜对了！幸运数字就是 {lucky_number}！")
        won = True
        break
    elif guess < lucky_number:
        print(f"📉 小了，再大一点！（剩余 {5 - guess_count} 次机会）\n")
    else:
        print(f"📈 大了，再小一点！（剩余 {5 - guess_count} 次机会）\n")

# 5次用完未猜中
if not won:
    print(f"\n😢 很遗憾，5次机会用完了！幸运数字是 {lucky_number}")
