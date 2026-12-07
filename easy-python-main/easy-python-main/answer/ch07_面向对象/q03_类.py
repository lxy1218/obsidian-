"""
第7章 面向对象 - 练习3：类
知识点：类的基本概念、类与实例的关系

题目描述：
    定义一个"手机"类(Phone)，包含品牌和价格属性。
"""

class Phone:
    """手机类 —— 这就是造手机的"图纸" """
    def __init__(self, brand, price):
        self.brand = brand   # 品牌
        self.price = price   # 价格


# 按照图纸，造出两部手机（创建实例）
phone1 = Phone("华为", 5999)
phone2 = Phone("苹果", 8999)

print("=== 我的手机 ===")
print(f"品牌: {phone1.brand}, 价格: {phone1.price}元")
print(f"品牌: {phone2.brand}, 价格: {phone2.price}元")

# 类是图纸，实例是产品
print(f"\nPhone 是什么？{type(Phone)}")      # <class 'type'>
print(f"phone1 是什么？{type(phone1)}")       # <class '__main__.Phone'>
print(f"phone2 是什么？{type(phone2)}")       # <class '__main__.Phone'>
