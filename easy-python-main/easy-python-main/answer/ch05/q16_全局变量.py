"""
第5章 函数入门 - 练习16：全局变量（参考答案）
"""

total_score = 0  # 全局变量


def show_score():
    """显示当前总得分"""
    print(f"当前总得分: {total_score}")


def play_round(round_num, points):
    """模拟一轮游戏，读取全局变量"""
    print(f"第{round_num}轮得了 {points} 分，当前总得分: {total_score}（还没学怎么修改全局变量呢！）")


print("游戏开始！", end="")
show_score()
play_round(1, 10)
play_round(2, 25)
play_round(3, 15)
print(f"\n提示：总得分一直是 {total_score}，因为我们还没学 global 关键字来修改它！")
