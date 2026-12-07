"""
第7章 面向对象 - 练习15：isinstance和issubclass
知识点：isinstance()类型检查、issubclass()继承关系检查

题目描述：
    isinstance(obj, Class) - 判断对象是否是某个类（或其子类）的实例
    issubclass(Sub, Parent) - 判断一个类是否是另一个类的子类

    利用上面的 Animal/Dog/Cat 继承关系，完成以下验证：
    1. 用 isinstance 检查各对象的类型
    2. 用 issubclass 检查类之间的继承关系
    3. 思考：为什么 isinstance(dog, Animal) 也是 True？

预期输出示例：
    === isinstance 检查 ===
    dog 是 Dog 的实例吗？True
    dog 是 Animal 的实例吗？True
    dog 是 Cat 的实例吗？False

    === issubclass 检查 ===
    Dog 是 Animal 的子类吗？True
    Cat 是 Animal 的子类吗？True
    Dog 是 Cat 的子类吗？False
"""

# TODO: 你的代码写在这里
