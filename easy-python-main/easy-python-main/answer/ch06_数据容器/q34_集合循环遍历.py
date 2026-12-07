"""
第6章 数据容器 - 练习34：集合循环遍历
知识点：遍历集合、抽奖模拟
"""

# 1. 创建参与者集合
participants = {"张三", "李四", "王五", "赵六", "钱七", "孙八", "周九", "吴十"}

print("=== 参与抽奖的同学 ===")
for name in participants:
    print(name, end=" ")
print(f"\n共 {len(participants)} 人参与抽奖")

# 2. 复制一份用于抽奖（pop会修改原集合）
lottery_pool = participants.copy()

# 3. 抽奖
print("\n=== 开始抽奖 ===")

# 一等奖1名
first_prize = lottery_pool.pop()
print(f"🥇 一等奖: {first_prize}")

# 二等奖2名
second_prize = []
for _ in range(2):
    second_prize.append(lottery_pool.pop())
print(f"🥈 二等奖: {', '.join(second_prize)}")

# 三等奖3名
third_prize = []
for _ in range(3):
    third_prize.append(lottery_pool.pop())
print(f"🥉 三等奖: {', '.join(third_prize)}")

# 4. 未中奖的人
print(f"\n=== 未中奖 ===")
remaining = ", ".join(lottery_pool)
print(remaining)
