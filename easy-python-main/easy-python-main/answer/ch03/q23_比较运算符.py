"""
第3章 Python核心基础 - 练习23：比较运算符（参考答案）
"""

# 设定答案
print("===== 猜数字游戏 =====")
answer = 42
print(f"正确答案是 {answer}")

# 第1次猜测
guess1 = 30
if guess1 < answer:
    print(f"第1次猜 {guess1}：猜小了！({guess1} < {answer} → {guess1 < answer})")

# 第2次猜测
guess2 = 50
if guess2 > answer:
    print(f"第2次猜 {guess2}：猜大了！({guess2} > {answer} → {guess2 > answer})")

# 第3次猜测
guess3 = 42
if guess3 == answer:
    print(f"第3次猜 {guess3}：恭喜猜对了！({guess3} == {answer} → {guess3 == answer})")

# 有趣的比较
print("===== 有趣的比较 =====")
print(f"1 == True → {1 == True}（惊不惊喜？）")
print(f"0 == False → {0 == False}")
print(f"\"abc\" < \"abd\" → {'abc' < 'abd'}（字符串按字母顺序比较）")
print(f"10 != 10 → {10 != 10}")
print(f"10 >= 10 → {10 >= 10}")
print(f"10 <= 9 → {10 <= 9}")
