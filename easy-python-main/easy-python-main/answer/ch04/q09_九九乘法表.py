"""
第4章 流程控制语句 - 练习9：九九乘法表（参考答案）
"""

# 打印九九乘法表
for i in range(1, 10):
    for j in range(1, i + 1):
        print(f"{j}×{i}={i*j}", end="\t")
    print()  # 每行结束后换行
