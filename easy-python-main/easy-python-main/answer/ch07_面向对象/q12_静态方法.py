"""
第7章 面向对象 - 练习12：静态方法
知识点：@staticmethod装饰器、静态方法的使用场景

题目描述：
    用@staticmethod定义一个利率计算的工具方法。
"""

class BankAccount:
    """银行账户类（带静态方法）"""
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    @staticmethod
    def calculate_interest(amount, rate, years):
        """
        计算利息（静态方法，不需要访问实例或类）
        :param amount: 本金
        :param rate: 年利率（百分比，如2.5表示2.5%）
        :param years: 存款年数
        :return: 利息金额
        """
        return amount * (rate / 100) * years


# 使用静态方法（可以通过类名调用，不需要创建实例）
print("=== 利息计算器 ===")

interest1 = BankAccount.calculate_interest(10000, 2.5, 3)
print(f"本金: 10000元, 年利率: 2.5%, 期限: 3年")
print(f"利息: {interest1}元")

interest2 = BankAccount.calculate_interest(50000, 3.0, 5)
print(f"\n本金: 50000元, 年利率: 3.0%, 期限: 5年")
print(f"利息: {interest2}元")

# 也可以通过实例调用（但没必要）
acc = BankAccount("张三", 10000)
interest3 = acc.calculate_interest(10000, 2.5, 3)
print(f"\n通过实例调用，结果一样: {interest3}元")
