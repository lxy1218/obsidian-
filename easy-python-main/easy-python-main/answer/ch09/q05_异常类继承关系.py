"""
第9章 错误与异常 - 练习5：异常类继承关系
知识点：异常类的继承层次，issubclass()，__mro__

题目描述：
    用代码验证Exception是ValueError、TypeError等的父类。
"""

print("=== 异常类继承关系 ===\n")

# 1. 用 issubclass() 验证继承关系
checks = [
    (ValueError, Exception, "ValueError", "Exception"),
    (TypeError, Exception, "TypeError", "Exception"),
    (ZeroDivisionError, ArithmeticError, "ZeroDivisionError", "ArithmeticError"),
    (FileNotFoundError, OSError, "FileNotFoundError", "OSError"),
    (KeyboardInterrupt, Exception, "KeyboardInterrupt", "Exception"),
]

for child, parent, child_name, parent_name in checks:
    result = issubclass(child, parent)
    marker = "← 注意！" if not result else ""
    print(f"{child_name} 是 {parent_name} 的子类吗？{result}  {marker}")

# 2. 打印 ValueError 的 MRO（方法解析顺序）
print(f"\nValueError 的继承链(MRO)：")
mro_names = [cls.__name__ for cls in ValueError.__mro__]
print(" -> ".join(mro_names))

# 3. 打印 KeyboardInterrupt 的继承链
print(f"\nKeyboardInterrupt 的继承链(MRO)：")
mro_names = [cls.__name__ for cls in KeyboardInterrupt.__mro__]
print(" -> ".join(mro_names))

# 4. 解释
print("\n" + "=" * 50)
print("💡 重要知识点：")
print("KeyboardInterrupt 直接继承 BaseException，不继承 Exception")
print("所以 except Exception 无法捕获 Ctrl+C，这是Python的设计：")
print("让用户始终可以用 Ctrl+C 终止程序！")
print()
print("异常层次结构：")
print("  BaseException")
print("  ├── KeyboardInterrupt  ← 不继承Exception")
print("  ├── SystemExit          ← 不继承Exception")
print("  └── Exception")
print("      ├── ValueError")
print("      ├── TypeError")
print("      ├── ArithmeticError")
print("      │   └── ZeroDivisionError")
print("      └── OSError")
print("          ├── FileNotFoundError")
print("          └── PermissionError")
