"""
第8章 函数进阶 - 练习25：外层作用域
知识点：嵌套函数中用 nonlocal 修改外层变量

题目描述：
    在嵌套函数中，内层函数可以读取外层变量，
    但修改需要用 nonlocal 关键字声明。

    1. 定义外层函数 outer()：
       - 定义变量 count = 0
       - 定义内层函数 inner()：
         - 用 nonlocal count 声明
         - count += 1
         - 打印 count
       - 调用 inner() 三次
    2. 演示不用 nonlocal 的情况（会报错）：
       - 定义 outer2()，内层直接 count += 1
       - 用 try-except 捕获错误
    3. 定义一个"累加器"嵌套函数：
       - 外层设 total = 0
       - 内层 add(n) 用 nonlocal 把 n 加到 total 上
       - 返回内层函数

预期输出示例：
    === nonlocal 修改外层变量 ===
    count = 1
    count = 2
    count = 3
    === 不用 nonlocal ===
    UnboundLocalError! 不能直接修改外层变量
    === 累加器 ===
    累加 10: 总计 10
    累加 20: 总计 30
    累加 5: 总计 35
"""

# TODO: 你的代码写在这里
