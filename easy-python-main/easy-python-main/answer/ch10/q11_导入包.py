"""
第10章 模块与包 - 练习11：导入包
知识点：用不同方式导入自己创建的包中的模块

题目描述：
    展示导入包的五种方式，用标准库演示。
"""

print("=== 五种导入包的方式 ===\n")

# ==================== 方式1: import 包 ====================
print("方式1: import json")
import json
data = {"name": "小明"}
print(f"  调用方式: json.dumps(data)")
print(f"  结果: {json.dumps(data, ensure_ascii=False)}")
print()

# ==================== 方式2: import 包.模块 ====================
print("方式2: import os.path")
import os.path
print(f"  调用方式: os.path.join('a', 'b')")
print(f'  结果: {os.path.join("a", "b", "c")}')
print()

# ==================== 方式3: from 包 import 模块 ====================
print("方式3: from os import path")
from os import path
print(f"  调用方式: path.exists('.')")
print(f'  结果: {path.exists(".")}')
print()

# ==================== 方式4: from 包.模块 import 函数 ====================
print("方式4: from os.path import join, exists")
from os.path import join, exists
print(f"  调用方式: join('a', 'b')（最简洁！）")
print(f'  结果: {join("a", "b")}')
print()

# ==================== 方式5: from 包 import * ====================
print("方式5: from json import *")
print("  导入 __all__ 中定义的所有内容")
print("  ⚠️ 不推荐！可能引起命名冲突")
print()

# 如果创建了练习10的 utils 包，还可以这样导入：
print("=" * 50)
print("💡 对应自定义 utils 包的导入方式：\n")
print("  方式1: import utils")
print("         utils.reverse('hello')")
print()
print("  方式2: import utils.string_tools")
print("         utils.string_tools.reverse('hello')")
print()
print("  方式3: from utils import math_tools")
print("         math_tools.factorial(5)")
print()
print("  方式4: from utils.string_tools import reverse")
print("         reverse('hello')  ← 最简洁")
print()
print("  方式5: from utils import *")
print("         取决于 __init__.py 中的 __all__")
