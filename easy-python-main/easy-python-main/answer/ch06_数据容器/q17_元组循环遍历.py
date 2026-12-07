"""
第6章 数据容器 - 练习17：元组循环遍历
知识点：遍历元组
"""

notices = ("下午2点全校大扫除", "明天运动会", "周五放假通知", "食堂新菜上线")

# for 循环遍历
print("=== 广播公告 ===")
for i, notice in enumerate(notices, start=1):
    print(f"📢 第{i}条公告：{notice}")

# while 循环遍历 —— 循环播放2轮
print("\n=== 循环播放2轮 ===")
round_num = 1
total_rounds = 2
i = 0
while round_num <= total_rounds:
    print(f"【第{round_num}轮】{notices[i]}")
    i += 1
    if i >= len(notices):
        i = 0
        round_num += 1
