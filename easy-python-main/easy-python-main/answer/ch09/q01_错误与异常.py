"""
第9章 错误与异常 - 练习1：错误与异常
知识点：语法错误(SyntaxError)、命名错误(NameError)、类型错误(TypeError)

题目描述：
    故意写出3种常见错误，在注释中解释原因和修复方法。
"""

print("=== 常见错误类型展示 ===\n")

# ========== 1. 语法错误(SyntaxError) ==========
print("1. 语法错误(SyntaxError)")
print("   错误代码: if True print('hello')")
print("   原因: if语句后面缺少冒号(:)")
print("   修复: if True: print('hello')")
print()

# 语法错误无法用 try-except 捕获（因为代码根本无法运行到那一步）
# 以下是错误示例（注释状态，取消注释会导致整个文件无法运行）：
# if True print("hello")     ← SyntaxError: expected ':'
# print("hello"              ← SyntaxError: '(' was never closed
# def 123func():             ← SyntaxError: invalid syntax

# 正确写法：
if True:
    print("   正确写法演示: if True: print('hello') → hello")
print()

# ========== 2. 命名错误(NameError) ==========
print("2. 命名错误(NameError)")
try:
    print(undefined_var)
except NameError as e:
    print(f"   错误代码: print(undefined_var)")
    print(f"   捕获到: {type(e).__name__}: {e}")
    print(f"   原因: 变量 undefined_var 未定义就使用了")
    print(f"   修复: 先定义变量再使用，如 undefined_var = '你好'")
print()

# ========== 3. 类型错误(TypeError) ==========
print("3. 类型错误(TypeError)")
try:
    result = "年龄:" + 18
except TypeError as e:
    print(f'   错误代码: "年龄:" + 18')
    print(f"   捕获到: {type(e).__name__}: {e}")
    print(f"   原因: 字符串不能直接和整数相加")
    print(f'   修复: "年龄:" + str(18) → 年龄:18')
print()

# 正确写法：
print(f"   正确写法演示: '年龄:' + str(18) → {'年龄:' + str(18)}")
print(f"   或者用f-string: f'年龄:{{18}}' → f'年龄:{18}'")
