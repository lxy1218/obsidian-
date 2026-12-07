"""
第10章 模块与包 - 练习4：导入模块
知识点：import的四种方式

题目描述：
    Python有四种导入模块的方式，请分别演示：
    1. import math                    —— 导入整个模块
    2. from math import sqrt, pi      —— 从模块导入指定内容
    3. from math import *             —— 导入模块所有内容（不推荐）
    4. import math as m               —— 导入模块并起别名

    对每种方式，请：
    - 写出导入语句
    - 调用模块中的函数，演示用法
    - 在注释中说明该方式的优缺点

预期输出示例：
    === 四种导入方式 ===

    方式1: import math
    math.sqrt(16) = 4.0

    方式2: from math import sqrt, pi
    sqrt(16) = 4.0, pi = 3.14159...

    方式3: from math import *
    ceil(3.2) = 4（直接使用，但不推荐！）

    方式4: import math as m
    m.floor(3.8) = 3
"""

# TODO: 你的代码写在这里
