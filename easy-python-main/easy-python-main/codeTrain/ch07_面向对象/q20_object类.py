"""
第7章 面向对象 - 练习20：object类
知识点：object基类、所有类都继承自object、内置方法

题目描述：
    在Python中，所有类都默认继承自 object 类。
    object 是所有类的"老祖宗"。

    请完成以下任务：
    1. 定义一个空的 MyClass 类（什么都不写，用pass）
    2. 验证 MyClass 是否继承自 object
    3. 查看 MyClass 从 object 继承了哪些方法
    4. 创建实例，调用继承自 object 的方法（如 __class__、__hash__）

预期输出示例：
    === object是万物之源 ===
    MyClass 继承自 object? True
    实例是 object 的实例? True
    MRO: ['MyClass', 'object']
    从object继承的方法数量: 很多个
    常用继承方法: __init__, __str__, __repr__, __eq__, __hash__...
"""

# TODO: 你的代码写在这里
