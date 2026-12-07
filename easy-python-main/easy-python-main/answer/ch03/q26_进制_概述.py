"""
第3章 Python核心基础 - 练习26：进制概述（参考答案）
"""

# 打印255的各种进制
print("===== 进制展示 =====")
num = 255
print(f"数字 {num} 的各种进制表示：")
print(f"十进制：{num}")
print(f"二进制：{bin(num)}")
print(f"八进制：{oct(num)}")
print(f"十六进制：{hex(num)}")

# 打印更多数字的进制表示
print("\n===== 更多有趣的数字 =====")
numbers = [10, 16, 100, 1024]
for n in numbers:
    print(f"  {n:>5} → 二进制:{bin(n):<14} 八进制:{oct(n):<8} 十六进制:{hex(n)}")
