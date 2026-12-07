"""
第7章 面向对象 - 练习24：抽象类
知识点：abc模块、ABC基类、@abstractmethod装饰器

题目描述：
    用abc模块定义抽象类，强制子类实现特定方法。
"""
from abc import ABC, abstractmethod


class Payment(ABC):
    """支付方式（抽象类）—— 不能直接使用，必须由子类实现"""

    @abstractmethod
    def pay(self, amount):
        """支付（子类必须实现）"""
        pass

    @abstractmethod
    def refund(self, amount):
        """退款（子类必须实现）"""
        pass


class WechatPay(Payment):
    """微信支付"""
    def pay(self, amount):
        print(f"[微信支付] 支付 {amount} 元成功 ✅")

    def refund(self, amount):
        print(f"[微信支付] 退款 {amount} 元成功 ✅")


class Alipay(Payment):
    """支付宝"""
    def pay(self, amount):
        print(f"[支付宝] 支付 {amount} 元成功 ✅")

    def refund(self, amount):
        print(f"[支付宝] 退款 {amount} 元成功 ✅")


class BrokenPay(Payment):
    """不完整的子类 —— 只实现了 pay，没实现 refund"""
    def pay(self, amount):
        print(f"支付 {amount} 元")


print("=== 抽象类测试 ===")

# 1. 不能直接实例化抽象类
try:
    p = Payment()
except TypeError as e:
    print(f"不能直接实例化抽象类: {e}")

# 2. 正常使用子类
wx = WechatPay()
ali = Alipay()

wx.pay(99.9)
ali.pay(199.0)
ali.refund(50.0)

# 3. 不完整的子类也不能实例化
try:
    bp = BrokenPay()
except TypeError as e:
    print(f"不完整的子类也不能实例化: {e}")

print(f"\n💡 提示：抽象类是一种\"契约\"，确保所有子类都遵守统一的接口规范")
