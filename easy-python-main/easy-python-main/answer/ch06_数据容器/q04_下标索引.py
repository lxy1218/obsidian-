"""
第6章 数据容器 - 练习4：下标索引
知识点：正向索引和反向索引
"""

cards = ["♠A", "♥K", "♦Q", "♣J", "♠10", "♥9", "♦8"]
print(f"一手牌: {cards}")

# 正向索引
print(f"第1张牌: {cards[0]}")
print(f"第3张牌: {cards[2]}")

# 反向索引
print(f"最后一张: {cards[-1]}")
print(f"倒数第3张: {cards[-3]}")

# 中间那张
mid = len(cards) // 2
print(f"中间那张: {cards[mid]}")

# 捕获索引越界
try:
    print(cards[100])
except IndexError:
    print(f"访问索引100: 索引越界啦！列表只有{len(cards)}张牌")
