"""
第10章 模块与包 - 练习9：包的分类
知识点：普通包（Regular Package）和命名空间包（Namespace Package）

题目描述：
    说明普通包(有__init__.py)和命名空间包的区别。
"""

print("=== 包的分类 ===\n")

# ==================== 1. 普通包 ====================
print("1. 普通包（Regular Package）")
print("   ✅ 有 __init__.py 文件")
print("   ✅ 导入包时自动执行 __init__.py 中的代码")
print("   ✅ 最常用的包类型，99%的情况都用这种")
print("   ✅ __init__.py 可以做初始化工作、定义 __all__、统一导出等")
print()
print("   目录结构示例：")
print("   my_package/")
print("   ├── __init__.py      ← 这个文件是关键！")
print("   ├── module_a.py")
print("   └── module_b.py")
print()

# ==================== 2. 命名空间包 ====================
print("2. 命名空间包（Namespace Package，Python 3.3+）")
print("   ❌ 没有 __init__.py 文件")
print("   ✅ 允许包分散在多个目录中")
print("   ⚠️ 较少使用，主要用于大型项目或插件系统")
print()
print("   使用场景：")
print("   假设有两个不同的项目目录，都有一个名为 'plugins' 的子目录：")
print("   /project_a/plugins/auth.py")
print("   /project_b/plugins/payment.py")
print("   → 如果 plugins 没有 __init__.py，Python会把它们合并为一个命名空间包")
print()

# ==================== 对比 ====================
print("=" * 50)
print("💡 对比总结：\n")
print("  特性              普通包          命名空间包")
print("  ─────────────────────────────────────────────")
print("  __init__.py      必须有          不能有")
print("  多目录合并        不支持          支持")
print("  使用频率          非常高          很少")
print("  推荐程度          ⭐⭐⭐⭐⭐        ⭐⭐")
print()
print("  建议：初学者只需掌握普通包即可！")

# 演示验证
print("\n验证：json 是普通包")
import json
print(f"  json.__file__ = {json.__file__}")
print(f"  → 有 __init__.py，是普通包 ✅")
