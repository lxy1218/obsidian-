"""
第7章 面向对象 - 练习10：实例方法
知识点：实例方法定义、self参数、方法中访问和修改实例属性

题目描述：
    为银行账户添加存款/取款/查询余额的实例方法。
"""

class BankAccount:
    """银行账户类（带实例方法）"""
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        """存款"""
        self.balance += amount
        print(f"存入 {amount} 元，成功！当前余额: {self.balance}元")

    def withdraw(self, amount):
        """取款"""
        if amount > self.balance:
            print(f"取出 {amount} 元，失败！余额不足（当前余额: {self.balance}元）")
        else:
            self.balance -= amount
            print(f"取出 {amount} 元，成功！当前余额: {self.balance}元")

    def check_balance(self):
        """查询余额"""
        print(f"当前余额: {self.balance}元")


# 创建账户并操作
acc = BankAccount("张三")

print("=== 张三的银行账户 ===")
acc.check_balance()
acc.deposit(5000)
acc.withdraw(2000)
acc.withdraw(5000)

print(f"最终余额: {acc.balance}元")
