"""
第10章 模块与包 - 练习7：包概述
知识点：什么是包，包的目录结构

题目描述：
    解释包的目录结构，用注释画出目录树。
"""

print("=== 包的目录结构 ===\n")

# 用 print 画出一个游戏包的目录结构
print("一个名为 game 的游戏包的目录结构：")
print()
print("game/                    ← 包（目录）")
print("├── __init__.py          ← 包的初始化文件（必须有！）")
print("├── player.py            ← 玩家模块")
print("├── enemy.py             ← 敌人模块")
print("└── items/               ← 子包（也是一个目录）")
print("    ├── __init__.py      ← 子包的初始化文件")
print("    ├── weapon.py        ← 武器模块")
print("    └── armor.py         ← 护甲模块")
print()

# 关键知识点
print("=" * 50)
print("💡 包的关键知识点：\n")

print("1. 包就是一个包含 __init__.py 的文件夹")
print("   __init__.py 可以是空文件，但必须存在！\n")

print("2. __init__.py 的作用：")
print("   - 标识该目录是一个Python包")
print("   - 在包被导入时自动执行")
print("   - 可以在里面定义包级别的变量和导入\n")

print("3. 导入包中模块的方式：")
print("   import game.player")
print("   from game import enemy")
print("   from game.items import weapon")
print("   from game.items.weapon import Sword\n")

# 用 os 模块展示目录结构的概念
import os

print("4. 用代码验证——查看一个标准库包的结构:")
import json
json_dir = os.path.dirname(json.__file__)
print(f"   json 包的路径: {json_dir}")
json_files = [f for f in os.listdir(json_dir) if f.endswith('.py')]
for f in sorted(json_files):
    print(f"   ├── {f}")
