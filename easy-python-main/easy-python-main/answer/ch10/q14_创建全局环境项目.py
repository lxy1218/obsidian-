"""
第10章 模块与包 - 练习14：创建全局环境项目
知识点：全局Python环境的概念及优缺点

题目描述：
    用注释和print说明全局环境的概念及优缺点。
"""

import sys
import os

print("=== 全局环境 ===\n")

# 当前 Python 信息
print("🐍 当前 Python 环境信息:")
print(f"   解释器路径: {sys.executable}")
print(f"   Python版本: {sys.version.split()[0]}")
print(f"   平台: {sys.platform}")
print()

# 模块搜索路径
print("📂 模块搜索路径 (sys.path):")
for i, p in enumerate(sys.path[:5]):
    print(f"   [{i}] {p}")
if len(sys.path) > 5:
    print(f"   ... 共 {len(sys.path)} 个路径")
print()

# 全局环境的概念
print("📌 什么是全局环境？")
print("   全局环境就是你系统中默认安装的 Python 环境。")
print("   所有项目共享同一个 Python 解释器和同一套第三方包。")
print("   就像所有人共用一个工具箱，谁都能往里面加工具。")
print()

# 优点
print("✅ 全局环境的优点：")
print("   1. 简单方便，不需要额外配置")
print("   2. 所有项目共享安装的包，不用重复安装")
print("   3. 适合学习和写简单的小脚本")
print()

# 缺点
print("❌ 全局环境的缺点：")
print("   1. 版本冲突 —— 项目A要 Flask 1.0，项目B要 Flask 2.0")
print("   2. 环境污染 —— 安装太多包，全局环境越来越臃肿")
print("   3. 难以复现 —— 别人的电脑上没有你装的那些包")
print("   4. 权限问题 —— 有些系统需要管理员权限才能全局安装")
print()

# 问题举例
print("📊 版本冲突举例：")
print("   项目A: 需要 requests 2.25 + Flask 1.0")
print("   项目B: 需要 requests 2.31 + Flask 3.0")
print("   全局环境只能装一个版本，必然有一个项目会出问题！")
print()

print("💡 结论：推荐使用虚拟环境来隔离项目依赖！")
print("   → 详见下一题：虚拟环境（venv）")
