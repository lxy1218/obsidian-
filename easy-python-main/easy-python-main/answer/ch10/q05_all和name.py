"""
第10章 模块与包 - 练习5：__all__和__name__
知识点：__all__控制导出，__name__=="__main__"判断运行方式

题目描述：
    在模块中定义__all__和使用__name__=="__main__"进行测试。
"""

import os

# ============================================================
# demo_module.py 的内容如下：
# ============================================================
#
# """demo_module.py - 演示 __all__ 和 __name__"""
#
# # __all__ 控制 from xxx import * 时导出哪些名称
# __all__ = ["public_func1", "public_func2"]
#
# def public_func1():
#     return "我是公开函数1"
#
# def public_func2():
#     return "我是公开函数2"
#
# def _private_func():
#     return "我是私有函数（以下划线开头）"
#
# # __name__ 判断模块是被直接运行还是被导入
# if __name__ == "__main__":
#     print("demo_module 被直接运行！")
#     print(f"测试: {public_func1()}")
#     print(f"测试: {public_func2()}")
#     print(f"测试: {_private_func()}")
# ============================================================

# 自动创建 demo_module.py
current_dir = os.path.dirname(os.path.abspath(__file__))
module_path = os.path.join(current_dir, "demo_module.py")

if not os.path.exists(module_path):
    content = '''"""demo_module.py - 演示 __all__ 和 __name__"""

# __all__ 控制 from xxx import * 时导出哪些名称
__all__ = ["public_func1", "public_func2"]

def public_func1():
    return "我是公开函数1"

def public_func2():
    return "我是公开函数2"

def _private_func():
    return "我是私有函数（以下划线开头）"

# 只有直接运行此文件时，下面的代码才会执行
if __name__ == "__main__":
    print("demo_module 被直接运行！")
    print(f"测试: {public_func1()}")
    print(f"测试: {public_func2()}")
    print(f"测试: {_private_func()}")
'''
    with open(module_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"✅ 已创建: demo_module.py\n")

# ===== 主程序 =====
print("=== __all__ 和 __name__ ===\n")

# 1. __name__ 的值
print(f"本文件的 __name__ = {__name__}")
print("（当模块被直接运行时，__name__ 就是 '__main__'）\n")

# 2. 导入 demo_module
import demo_module

print(f"demo_module 的 __name__ = {demo_module.__name__}")
print("（被导入时，__name__ 就是模块名，不是 '__main__'）\n")

# 3. 测试 __all__
print("测试 __all__ 的效果：")
print(f"  public_func1(): {demo_module.public_func1()}")
print(f"  public_func2(): {demo_module.public_func2()}")
print(f"  _private_func(): {demo_module._private_func()}")
print()
print("  注意: _private_func 虽然可以通过 demo_module._private_func() 访问，")
print("  但使用 from demo_module import * 时，它不会被导入！")
print(f"  demo_module.__all__ = {demo_module.__all__}")
