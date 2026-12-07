"""
第10章 模块与包 - 练习10：创建包
知识点：创建包目录结构，编写 __init__.py

题目描述：
    创建一个 utils 工具包，目录结构如下：
    
    utils/
    ├── __init__.py          # 包初始化文件
    ├── string_tools.py      # 字符串工具模块
    └── math_tools.py        # 数学工具模块

    各文件内容要求：
    1. string_tools.py:
       - reverse(s): 反转字符串
       - count_chars(s): 统计字符串中每个字符出现的次数（返回字典）
       - is_palindrome(s): 判断是否是回文

    2. math_tools.py:
       - factorial(n): 计算阶乘
       - is_prime(n): 判断是否是素数
       - fibonacci(n): 返回前n个斐波那契数

    3. __init__.py:
       - 导入两个模块的主要函数

    创建好包后，在本文件中导入并测试。

预期输出示例：
    === 测试 utils 工具包 ===

    字符串工具:
    reverse("hello") = olleh
    is_palindrome("racecar") = True
    count_chars("hello") = {'h': 1, 'e': 1, 'l': 2, 'o': 1}

    数学工具:
    factorial(5) = 120
    is_prime(17) = True
    fibonacci(8) = [1, 1, 2, 3, 5, 8, 13, 21]
"""

# TODO: 先创建 utils 包目录和文件，然后在这里导入并测试
