"""
第7章 面向对象 - 练习9：类属性
知识点：类属性 vs 实例属性、类属性的共享特性

题目描述：
    用类属性记录"账户总数"，每创建一个账户自动+1。
"""

class BankAccount:
    """银行账户类（带类属性）"""
    count = 0  # 类属性：记录账户总数

    def __init__(self, owner, balance=0):
        self.owner = owner       # 实例属性
        self.balance = balance   # 实例属性
        BankAccount.count += 1   # 每创建一个账户，总数+1
        print(f"创建账户: {self.owner}")


# 创建3个账户
acc1 = BankAccount("张三")
acc2 = BankAccount("李四", 2000)
acc3 = BankAccount("王五", 5000)

print(f"当前账户总数: {BankAccount.count}")

# 类属性可以通过类名或实例访问
print(f"\n通过类名访问: BankAccount.count = {BankAccount.count}")
print(f"通过实例访问: acc1.count = {acc1.count}")

# 注意：不要通过实例修改类属性（会变成实例属性）
# acc1.count = 100  # 这会创建一个 acc1 独有的实例属性，不影响类属性！
