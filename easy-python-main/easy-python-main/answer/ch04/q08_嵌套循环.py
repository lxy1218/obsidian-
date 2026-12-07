"""
第4章 流程控制语句 - 练习8：星号直角三角形（参考答案）
"""

# 正直角三角形
print("--- 正直角三角形 ---")
for i in range(1, 6):
    for j in range(i):
        print("*", end="")
    print()  # 换行

# 倒直角三角形
print("\n--- 倒直角三角形 ---")
for i in range(5, 0, -1):
    for j in range(i):
        print("*", end="")
    print()

# 等腰三角形（5行）
print("\n--- 等腰三角形 ---")
rows = 5
for i in range(1, rows + 1):
    # 打印前导空格
    for j in range(rows - i):
        print(" ", end="")
    # 打印星号（每行 2*i-1 个）
    for k in range(2 * i - 1):
        print("*", end="")
    print()
