"""
第3章 Python核心基础 - 练习17：字符串（参考答案）
"""

# 定义名片信息
name = "张三"
job = "Python开发工程师"
email = "zhangsan@code.com"
motto = "代码改变世界"

# 用字符串重复制作分隔线
border = "═" * 30

# 打印名片
print("╔" + border + "╗")
print("║" + "        个 人 名 片           " + "║")
print("╠" + border + "╣")
print("║  姓名：\t" + name + "               ║")
print("║  职业：\t" + job + "    ║")
print("║  邮箱：\t" + email + "  ║")
print("║  格言：\t\"" + motto + "\"      ║")
print("╚" + border + "╝")

# 用转义字符打印路径
print("\n文件路径示例：C:\\Users\\张三\\Documents")
