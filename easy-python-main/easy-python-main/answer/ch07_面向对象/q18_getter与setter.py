"""
第7章 面向对象 - 练习18：getter与setter
知识点：@property装饰器、属性验证、封装

题目描述：
    用@property为"年龄"属性添加验证，不允许负数或超过150。
"""

class Person:
    """人类"""
    def __init__(self, name, age):
        self.name = name
        self.age = age  # 这里会自动调用 setter 进行验证

    @property
    def age(self):
        """getter: 读取年龄"""
        return self._age

    @age.setter
    def age(self, value):
        """setter: 写入年龄（带验证）"""
        if value < 0:
            raise ValueError("年龄不能为负数！")
        if value > 150:
            raise ValueError("年龄不能超过150岁！")
        self._age = value


# 创建实例
p = Person("张三", 25)

print("=== 属性验证测试 ===")
print(f"{p.name} 的年龄: {p.age}")

# 正常修改
print("修改年龄为 30...")
p.age = 30
print(f"{p.name} 的年龄: {p.age}")

# 异常赋值测试
try:
    p.age = -5
except ValueError as e:
    print(f"尝试设为 -5: {e}")

try:
    p.age = 200
except ValueError as e:
    print(f"尝试设为 200: {e}")

print(f"\n💡 提示：@property 让属性访问看起来和普通属性一样，但背后有验证逻辑")
