"""
第10章 模块与包 - 练习11：导入包
知识点：用不同方式导入包中的模块

题目描述：
    假设你已经创建了练习10中的 utils 包，现在用不同方式导入它：
    
    1. import utils                           —— 导入包
    2. import utils.string_tools              —— 导入包中的模块
    3. from utils import math_tools           —— 从包中导入模块
    4. from utils.string_tools import reverse —— 从包的模块中导入函数
    5. from utils import *                    —— 导入包的所有公开内容

    对每种方式，说明调用函数时的写法差异。

    注意：请先完成练习10，创建 utils 包！

预期输出示例：
    === 五种导入包的方式 ===

    方式1: import utils
    调用方式: utils.string_tools.reverse("hello")

    方式2: import utils.string_tools
    调用方式: utils.string_tools.reverse("hello")

    方式3: from utils import math_tools
    调用方式: math_tools.factorial(5)

    方式4: from utils.string_tools import reverse
    调用方式: reverse("hello")（最简洁）

    方式5: from utils import *
    （取决于 __init__.py 中的 __all__ 定义）
"""

# TODO: 你的代码写在这里（需要先完成练习10创建utils包）
