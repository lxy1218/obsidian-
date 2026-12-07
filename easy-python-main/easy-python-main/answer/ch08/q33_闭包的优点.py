"""
第8章 函数进阶 - 练习33：闭包的优点
知识点：用闭包实现数据隐藏
"""

# 1. 银行账户闭包
print("=== 银行账户 ===")

def make_account(owner, balance):
    def deposit(amount):
        nonlocal balance
        balance += amount
        print(f"{owner} 存款 {amount}，余额: {balance}")

    def withdraw(amount):
        nonlocal balance
        if amount > balance:
            print(f"余额不足！当前余额: {balance}，取款: {amount}")
        else:
            balance -= amount
            print(f"{owner} 取款 {amount}，余额: {balance}")

    def get_balance():
        print(f"{owner} 当前余额: {balance}")
        return balance

    return {"deposit": deposit, "withdraw": withdraw, "get_balance": get_balance}

# 2. 创建账户并操作
account = make_account("小明", 1000)
account["deposit"](500)
account["withdraw"](200)
account["get_balance"]()
account["withdraw"](1000)

# 3. 数据隐藏
print("=== 数据隐藏 ===")
print("外部无法直接访问 balance 变量，只能通过接口操作")
