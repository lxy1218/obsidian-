"""
第9章 错误与异常 - 练习12：自定义异常类
知识点：继承Exception创建自定义异常，异常的属性

题目描述：
    自定义InsufficientBalanceError异常类用于银行取款。
"""


# 自定义异常类
class InsufficientBalanceError(Exception):
    """余额不足异常"""

    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        self.shortage = amount - balance  # 差额
        # 调用父类构造函数，设置异常消息
        super().__init__(
            f"余额不足！当前余额 ¥{balance:.2f}，"
            f"无法取出 ¥{amount:.2f}，"
            f"还差 ¥{self.shortage:.2f}"
        )


# 银行账户类
class BankAccount:
    """银行账户"""

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        print(f"创建账户: {owner}, 余额: ¥{balance:.2f}")

    def deposit(self, amount):
        """存款"""
        if amount <= 0:
            raise ValueError("存款金额必须大于零")
        self.balance += amount
        print(f"  存款 ¥{amount:.2f}, 余额: ¥{self.balance:.2f}")

    def withdraw(self, amount):
        """取款"""
        if amount <= 0:
            raise ValueError("取款金额必须大于零")
        if amount > self.balance:
            raise InsufficientBalanceError(self.balance, amount)
        self.balance -= amount
        print(f"  取款 ¥{amount:.2f}, 余额: ¥{self.balance:.2f}")


print("=== 银行账户系统 ===\n")

# 创建账户
account = BankAccount("小明", 1000)

# 存款
account.deposit(500)

# 取款（成功）
account.withdraw(200)

# 取款（余额不足）
print(f"\n尝试取款 ¥2000.00...")
try:
    account.withdraw(2000)
except InsufficientBalanceError as e:
    print(f"  ❌ 交易失败: {e}")
    # 还可以访问异常的自定义属性
    print(f"     当前余额: ¥{e.balance:.2f}")
    print(f"     请求金额: ¥{e.amount:.2f}")
    print(f"     差额: ¥{e.shortage:.2f}")

# 验证自定义异常的继承关系
print(f"\n💡 InsufficientBalanceError 是 Exception 的子类吗？"
      f"{issubclass(InsufficientBalanceError, Exception)}")
