"""
第10章 模块与包 - 练习2：模块的分类
知识点：标准库模块、第三方模块、自定义模块

题目描述：
    分别使用标准库、第三方库概念说明、自定义模块。
"""

print("=== 模块的三大分类 ===\n")

# ==================== 1. 标准库模块 ====================
print("1. 标准库模块（Python自带，直接import就能用）")
import math

print(f"   math.pi = {math.pi}")
radius = 5
area = math.pi * radius ** 2
print(f"   半径为{radius}的圆面积 = {area:.2f}")
print()

# ==================== 2. 第三方模块 ====================
print("2. 第三方模块（需要pip安装）")
print("   安装方式: pip install 包名")
print("   常见第三方模块：")
print("   - requests: 网络请求")
print("   - numpy: 科学计算")
print("   - pandas: 数据处理")
print("   - flask: Web开发")
print("   - pillow: 图像处理")
print()

# 尝试导入一个第三方模块
try:
    import requests
    print(f"   ✅ requests 已安装，版本: {requests.__version__}")
except ImportError:
    print("   ⚠️ requests 未安装（可以运行: pip install requests）")
print()

# ==================== 3. 自定义模块 ====================
print("3. 自定义模块（自己写的.py文件）")
print("   任何 .py 文件都可以作为模块被导入！")
print("   例如: 创建 my_module.py，就可以 import my_module")
print()

# 演示：当前文件本身也是一个模块
print(f"   当前文件的模块名: {__name__}")
print(f"   （直接运行时模块名是 __main__）")
