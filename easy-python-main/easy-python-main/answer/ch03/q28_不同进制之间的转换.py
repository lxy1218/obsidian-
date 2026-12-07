"""
第3章 Python核心基础 - 练习28：不同进制之间的转换（参考答案）
"""

# 十进制转其他进制
print("===== 进制转换工具 =====")
num = 42
print(f"十进制 {num} 转换结果：")
# 去掉0b/0o/0x前缀，只显示数字部分
print(f"  → 二进制：{bin(num)[2:]}")
print(f"  → 八进制：{oct(num)[2:]}")
print(f"  → 十六进制：{hex(num)[2:]}")

# 其他进制转十进制
print("\n===== 其他进制 → 十进制 =====")
# int(字符串, 基数) 可以把任意进制的字符串转为十进制
print(f'二进制 "101010" → 十进制：{int("101010", 2)}')
print(f'八进制 "52" → 十进制：{int("52", 8)}')
print(f'十六进制 "2a" → 十进制：{int("2a", 16)}')

# 打印0-15的进制对照表
print("\n===== 0-15 进制对照表 =====")
print(f"{'十进制':>6} | {'二进制':>6} | {'八进制':>6} | {'十六进制':>6}")
print("-" * 40)
for i in range(16):
    # 用format格式化，二进制补齐4位
    binary = format(i, '04b')
    octal = format(i, 'o')
    hexadecimal = format(i, 'x')
    print(f"{i:>6} | {binary:>6} | {octal:>6} | {hexadecimal:>6}")
