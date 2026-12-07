"""
第8章 函数进阶 - 练习27：内建作用域
知识点：重新定义 print 变量名遮蔽内建函数，理解 LEGB 规则
"""

import builtins

# 1. 正常使用内建函数
print("=== 正常使用内建函数 ===")
print("Hello!")
print(f"长度: {len('Hello')}")

# 2. 变量名遮蔽
print("=== 变量名遮蔽 ===")
print = "我是字符串，不是函数"

try:
    print("测试")
except TypeError:
    builtins.print("print 被遮蔽了: TypeError!")

del print  # 恢复
print("恢复后: print 又能用了!")

# 3. LEGB 查找顺序
print("=== LEGB 顺序 ===")
x = "全局"

def outer():
    x = "外层"

    def inner():
        x = "局部"
        print(f"inner 中 x = {x}")

    inner()
    print(f"outer 中 x = {x}")

outer()
print(f"全局 x = {x}")

# 4. 查看内建作用域
print("=== 内建作用域 ===")
builtin_names = [n for n in dir(builtins) if not n.startswith("_")]
show_names = ["print", "len", "range", "int", "str"]
print(f"部分内建名字: {show_names}")
