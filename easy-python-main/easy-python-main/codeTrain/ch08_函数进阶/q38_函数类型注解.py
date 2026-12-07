"""
第8章 函数进阶 - 练习38：函数类型注解
知识点：为函数参数和返回值添加类型注解

题目描述：
    函数类型注解可以标注参数类型和返回值类型，
    提高代码可读性。

    1. 定义带注解的函数：
       - greet(name: str) -> str：返回问候语
       - add(a: int, b: int) -> int：返回两数之和
       - average(nums: list[float]) -> float：返回平均值
    2. 定义带默认值的注解函数：
       - repeat(text: str, times: int = 3) -> str
         返回重复 times 次的文本
    3. 用 __annotations__ 查看函数的注解
    4. 定义返回多种类型的函数：
       - safe_divide(a: float, b: float) -> float | str
         除零时返回错误信息字符串
    5. 用 typing 模块的 Callable 注解高阶函数

预期输出示例：
    === 基本函数注解 ===
    greet("小明") = 你好, 小明!
    add(10, 20) = 30
    average([1, 2, 3, 4, 5]) = 3.0
    === 默认值 ===
    repeat("哈", 3) = 哈哈哈
    === 查看注解 ===
    greet 的注解: {'name': <class 'str'>, 'return': <class 'str'>}
    === 安全除法 ===
    10 / 3 = 3.3333333333333335
    10 / 0 = 错误：除数不能为零
"""

# TODO: 你的代码写在这里
