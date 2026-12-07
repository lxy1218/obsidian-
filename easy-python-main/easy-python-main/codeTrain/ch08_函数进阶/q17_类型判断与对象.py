"""
第8章 函数进阶 - 练习17：类型判断与对象
知识点：type/isinstance/id/dir/hasattr/getattr 探索对象

题目描述：
    Python 提供了多种探索对象的内置函数。

    1. type()：判断以下变量的类型
       a = 42, b = "hello", c = [1,2], d = (1,2), e = {1,2}, f = {"a":1}
    2. isinstance()：判断变量是否为某种类型
       - 判断 42 是否为 int
       - 判断 "hello" 是否为 (int, str)（可以传元组判断多种类型）
    3. id()：比较两个变量的 id
       x = [1, 2, 3]
       y = x
       z = [1, 2, 3]
       分别比较 x 和 y、x 和 z 的 id 是否相同
    4. dir()：查看字符串对象有哪些方法（只打印不以_开头的）
    5. hasattr/getattr：检查字符串是否有 upper 方法，并用 getattr 调用它

预期输出示例：
    === type ===
    42 的类型: <class 'int'>
    ...
    === isinstance ===
    42 是 int 吗？True
    'hello' 是 (int, str) 吗？True
    === id 比较 ===
    x 和 y 的 id 相同: True（是同一个对象）
    x 和 z 的 id 相同: False（不是同一个对象）
    === dir（部分） ===
    字符串的方法: ['capitalize', 'casefold', ...]
    === hasattr/getattr ===
    字符串有 upper 方法吗？True
    用 getattr 调用: HELLO
"""

# TODO: 你的代码写在这里
