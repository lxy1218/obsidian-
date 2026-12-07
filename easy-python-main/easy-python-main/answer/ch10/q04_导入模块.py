"""
第10章 模块与包 - 练习4：导入模块
知识点：import的四种方式

题目描述：
    用import/from...import/from...import */import...as四种方式导入模块。
"""

print("=== 四种导入方式 ===\n")

# ==================== 方式1: import 模块名 ====================
print("方式1: import math")
import math
print(f"  math.sqrt(16) = {math.sqrt(16)}")
print(f"  math.pi = {math.pi:.5f}")
print("  优点: 清晰明了，知道函数来自哪个模块")
print("  缺点: 每次调用都要写模块名前缀")
print()

# ==================== 方式2: from 模块 import 函数 ====================
print("方式2: from math import sqrt, pi")
from math import sqrt, pi
print(f"  sqrt(16) = {sqrt(16)}")
print(f"  pi = {pi:.5f}")
print("  优点: 调用时不需要模块名前缀，代码更简洁")
print("  缺点: 如果多个模块有同名函数，可能会冲突")
print()

# ==================== 方式3: from 模块 import * ====================
print("方式3: from math import *")
from math import *
print(f"  ceil(3.2) = {ceil(3.2)}")
print(f"  floor(3.8) = {floor(3.8)}")
print("  优点: 可以直接使用模块中所有函数")
print("  ⚠️ 缺点: 不推荐！可能导致命名冲突，不清楚函数来源")
print()

# ==================== 方式4: import 模块 as 别名 ====================
print("方式4: import math as m")
import math as m
print(f"  m.factorial(5) = {m.factorial(5)}")
print(f"  m.log2(8) = {m.log2(8)}")
print("  优点: 模块名太长时可以用短别名，如 import numpy as np")
print("  缺点: 需要记住别名")
print()

# 总结
print("=" * 50)
print("💡 推荐使用方式1和方式2，避免使用方式3")
print("   方式4常见于数据科学领域：")
print("   import numpy as np")
print("   import pandas as pd")
print("   import matplotlib.pyplot as plt")
