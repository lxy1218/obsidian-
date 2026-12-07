"""
第8章 函数进阶 - 练习31：闭包保存外层变量
知识点：用 __closure__ 验证闭包记住了外层变量

题目描述：
    闭包会把外层变量保存在 __closure__ 属性中，
    可以通过 cell_contents 查看保存的值。

    1. 定义 make_power(exp)：
       - 内层函数 power(base) 返回 base ** exp
       - 返回 power
    2. 创建 square = make_power(2) 和 cube = make_power(3)
    3. 用 __closure__ 查看闭包保存的变量：
       - 打印 square.__closure__
       - 打印每个 cell 的 cell_contents
    4. 定义 make_greeting(prefix, suffix)：
       - 内层函数 greet(name) 返回 f"{prefix}{name}{suffix}"
       - 返回 greet
    5. 验证多个外层变量都被保存了

预期输出示例：
    === 幂运算闭包 ===
    square(5) = 25
    cube(5) = 125
    === 查看 __closure__ ===
    square 的闭包变量个数: 1
    square 保存的值: 2
    cube 保存的值: 3
    === 多变量闭包 ===
    结果: 【你好 小明！】
    闭包变量个数: 2
    保存的值: ['【你好 ', '！】']
"""

# TODO: 你的代码写在这里
