"""
第7章 面向对象 - 练习8：实例属性
知识点：__init__中定义实例属性、实例属性的访问和修改

题目描述：
    定义一个"银行账户"类，在__init__中定义实例属性。
"""

class BankAccount:
    """银行账户类"""
    def __init__(self, owner, balance=0):
        """
        初始化银行账户
        :param owner: 户主姓名
        :param balance: 余额，默认为0
        """
        self.owner = owner
        self.balance = balance


# 创建两个账户
acc1 = BankAccount("张三")
acc2 = BankAccount("李四", 5000)

# 打印初始信息
print("=== 账户信息 ===")
print(f"户主: {acc1.owner}, 余额: {acc1.balance}元")
print(f"户主: {acc2.owner}, 余额: {acc2.balance}元")

# 直接修改余额属性
acc1.balance = 1000
print(f"\n张三 存了1000元后：")
print(f"户主: {acc1.owner}, 余额: {acc1.balance}元")

# 每个实例的属性是独立的
print(f"\n李四的余额没变: {acc2.balance}元")
