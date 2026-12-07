"""
第8章 函数进阶 - 练习19：字符串辅助
知识点：ord/chr/bin/oct/hex/format 编码和进制操作
"""

# 1. ord/chr
print("=== ord/chr ===")
print(f"'A'的ASCII码: {ord('A')}, 'Z'的ASCII码: {ord('Z')}")
alphabet = "".join(chr(i) for i in range(ord('a'), ord('z') + 1))
print(f"字母表: {alphabet}")

# 2. 进制转换
print("=== 进制转换 ===")
print(f"255的二进制: {bin(255)}")
print(f"255的八进制: {oct(255)}")
print(f"255的十六进制: {hex(255)}")

# 3. format 格式化
print("=== format格式化 ===")
print(f"255 → {format(255, 'b')} (二进制无前缀)")
print(f"42 → {format(42, '08b')} (8位补零)")
print(f"255 → {format(255, 'X')} (十六进制大写)")

# 4. ASCII 码表
print("=== ASCII码表 ===")
print(f"{'字符':<6}{'十进制':<8}{'二进制':<12}{'十六进制'}")
chars = [chr(i) for i in range(ord('0'), ord('9') + 1)]
chars += [chr(i) for i in range(ord('A'), ord('F') + 1)]
for c in chars:
    code = ord(c)
    print(f"{c:<6}{code:<8}{format(code, '08b'):<12}{format(code, 'X')}")
