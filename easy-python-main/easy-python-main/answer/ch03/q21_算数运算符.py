"""
第3章 Python核心基础 - 练习21：算数运算符（参考答案）
"""

# 定义两个数字
print("===== 简易计算器 =====")
a = 15
b = 4

# 演示七种运算
print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b}")
print(f"{a} // {b} = {a // b}（整除，只取整数部分）")
print(f"{a} % {b} = {a % b}（取余，只取余数部分）")
print(f"{a} ** {b} = {a ** b}（{a}的{b}次方）")

# 解决分组问题
print("===== 实际应用：分组问题 =====")
students = 47
group_size = 6

# 完整的组数
full_groups = students // group_size
# 最后一组剩余人数
remaining = students % group_size
# 总组数（如果有剩余就多一组）
total_groups = full_groups + (1 if remaining > 0 else 0)

print(f"{students}个同学，每组{group_size}人")
print(f"需要 {total_groups} 组（{full_groups}组满员 + 1组不满）")
print(f"最后一组坐 {remaining} 人")
