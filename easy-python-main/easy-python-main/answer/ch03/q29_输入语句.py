"""
第3章 Python核心基础 - 练习29：输入语句（参考答案）
"""

print("===== 个人档案生成器 =====")

# 用input()获取用户信息
name = input("请输入你的姓名：")
age_str = input("请输入你的年龄：")
hobby = input("请输入你的爱好：")
motto = input("请输入你的座右铭：")

# 将年龄转为整数
age = int(age_str)

# 根据年龄判断称呼
if age < 18:
    title = name + "同学"
elif age <= 60:
    title = name + "先生/女士"
else:
    title = name + "老人家"

# 格式化输出档案
border = "═" * 30
print()
print("╔" + border + "╗")
print("║        个 人 档 案           ║")
print("╠" + border + "╣")
print(f"  姓名：{name}")
print(f"  称呼：{title}")
print(f"  年龄：{age}岁")
print(f"  爱好：{hobby}")
print(f"  座右铭：{motto}")
print("╚" + border + "╝")
