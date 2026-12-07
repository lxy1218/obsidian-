"""
第8章 函数进阶 - 练习13：输入与输出
知识点：print 的 sep、end 参数，格式化输出
"""

# 1. 日期
print("=== 日期 ===")
print(2026, 4, 14, sep="-")

# 2. 路径
print("=== 路径 ===")
print("home", "user", "documents", sep="/")

# 3. 倒计时
print("=== 倒计时 ===")
for i in range(5, 0, -1):
    print(i, end=" ")
print("发射！")

# 4. 成绩表
print("=== 成绩表 ===")
print("姓名", "语文", "数学", "英语", sep="\t")
print("小明", 92, 88, 95, sep="\t")
print("小红", 85, 96, 90, sep="\t")
print("小刚", 78, 82, 88, sep="\t")
