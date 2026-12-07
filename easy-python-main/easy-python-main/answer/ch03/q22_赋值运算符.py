"""
第3章 Python核心基础 - 练习22：赋值运算符（参考答案）
"""

print("===== 银行账户流水 =====")
balance = 10000
print(f"初始余额：{balance}元")

# 工资入账
balance += 8000
print(f"[+] 工资入账 +8000元 → 余额：{balance}元")

# 房租支出
balance -= 3000
print(f"[-] 房租支出 -3000元 → 余额：{balance}元")

# 餐饮支出
balance -= 1500
print(f"[-] 餐饮支出 -1500元 → 余额：{balance}元")

# 投资收益（涨了10%）
balance *= 1.1
print(f"[×] 投资收益 ×1.1  → 余额：{balance}元")

# AA平分
balance //= 2
print(f"[÷] AA平分 ÷2     → 余额：{balance}元")
