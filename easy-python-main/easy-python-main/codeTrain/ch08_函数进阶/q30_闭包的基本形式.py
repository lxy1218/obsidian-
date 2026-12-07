"""
第8章 函数进阶 - 练习30：闭包的基本形式
知识点：实现"问候语生成器"闭包

题目描述：
    闭包的基本形式：外层函数接收参数，返回内层函数，
    内层函数使用外层的参数。

    1. 定义 make_greeter(greeting)：
       - 内层函数 greet(name) 返回 f"{greeting}, {name}!"
       - 返回 greet
    2. 创建不同的问候器：
       - hello = make_greeter("你好")
       - hi = make_greeter("嗨")
       - bye = make_greeter("再见")
    3. 用不同问候器问候不同的人
    4. 定义 make_multiplier(factor)：
       - 内层函数 multiply(x) 返回 x * factor
       - 返回 multiply
    5. 创建 double 和 triple，分别测试

预期输出示例：
    === 问候语生成器 ===
    你好, 小明!
    嗨, 小红!
    再见, 小刚!
    你好, 老师!
    === 乘法器 ===
    double(5) = 10
    triple(5) = 15
    double(100) = 200
"""

# TODO: 你的代码写在这里
