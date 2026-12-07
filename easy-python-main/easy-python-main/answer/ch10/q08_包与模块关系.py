"""
第10章 模块与包 - 练习8：包与模块关系
知识点：包是"模块的文件夹"，用来组织管理模块

题目描述：
    用注释和代码说明包是"模块的文件夹"。
"""

print("=== 包与模块的关系 ===\n")

# 比喻说明
print("📄 模块 = 一个 .py 文件（好比一本书）")
print("📁 包 = 一个文件夹 + __init__.py（好比一个书架，里面放着多本书）")
print("📚 子包 = 书架上的分类隔板（书架中的小书架）")
print()

# 用代码验证
import json
import math

print("=" * 50)
print("验证：json 是一个包（文件夹型模块）")
print(f"  json.__file__    = {json.__file__}")
print(f"  json.__package__ = {json.__package__}")
print(f"  hasattr(json, '__path__') = {hasattr(json, '__path__')}")
print(f"  → __file__ 指向 __init__.py，说明 json 是一个包！")
print()

print("验证：math 是一个模块（单文件模块）")
print(f"  math.__file__    = {math.__file__}")
print(f"  math.__package__ = {math.__package__!r}")
print(f"  hasattr(math, '__path__') = {hasattr(math, '__path__')}")
print(f"  → math 没有 __path__，说明它是一个普通模块，不是包！")
print()

# 关键区别
print("=" * 50)
print("💡 如何区分包和模块：\n")
print("  判断方法: 看有没有 __path__ 属性")
print("  - 包(Package): 有 __path__，__file__ 指向 __init__.py")
print("  - 模块(Module): 没有 __path__，__file__ 指向 .py 文件")
print()
print("  本质上: 包也是一种模块！只是它用文件夹来组织代码。")
print("  包可以包含: 子模块(.py文件) + 子包(子文件夹)")
