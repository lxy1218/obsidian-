"""
第7章 面向对象 - 练习7：自定义方法
知识点：实例方法的定义和调用

题目描述：
    为猫类添加"喵喵叫""吃饭""睡觉"等方法。
"""

class Cat:
    """宠物猫类（带自定义方法）"""
    def __init__(self, name, breed, age):
        self.name = name
        self.breed = breed
        self.age = age

    def meow(self):
        """喵喵叫"""
        print(f"{self.name}: 喵喵喵~")

    def eat(self, food):
        """吃东西"""
        print(f"{self.name} 正在吃 {food}，真香！")

    def sleep(self, hours):
        """睡觉"""
        print(f"{self.name} 睡了 {hours} 小时，精神满满！")

    def introduce(self):
        """自我介绍"""
        print(f"大家好，我叫{self.name}，是一只{self.breed}，今年{self.age}岁啦！")


# 创建一只猫
cat = Cat("咪咪", "英短蓝猫", 3)

# 调用各种方法
cat.meow()
cat.eat("小鱼干")
cat.sleep(8)

print("\n=== 自我介绍 ===")
cat.introduce()
