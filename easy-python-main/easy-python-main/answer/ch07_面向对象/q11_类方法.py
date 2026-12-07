"""
第7章 面向对象 - 练习11：类方法
知识点：@classmethod装饰器、cls参数、工厂方法

题目描述：
    用@classmethod定义一个工厂方法，从字符串"张三-1000"创建账户。
"""

class BankAccount:
    """银行账户类（带类方法）"""
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    @classmethod
    def from_string(cls, info_str):
        """
        工厂方法：从字符串创建账户
        :param info_str: 格式为 "姓名-余额" 的字符串
        :return: BankAccount 实例
        """
        name, balance = info_str.split("-")
        return cls(name, int(balance))  # cls 就是 BankAccount

    def show_info(self):
        """显示账户信息"""
        print(f"户主: {self.owner}, 余额: {self.balance}元")


# 普通方式创建
print("=== 普通方式创建 ===")
acc1 = BankAccount("李四", 2000)
acc1.show_info()

# 用类方法从字符串创建
print("\n=== 从字符串创建（工厂方法） ===")
acc2 = BankAccount.from_string("张三-1000")
acc2.show_info()

# 批量从字符串创建
print("\n=== 批量创建 ===")
data = ["王五-3000", "赵六-500", "孙七-8000"]
for s in data:
    acc = BankAccount.from_string(s)
    acc.show_info()
