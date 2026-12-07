"""
第9章 错误与异常 - 练习3：异常处理初级
知识点：try-except基本语法，捕获ValueError

题目描述：
    用try-except捕获用户输入非数字时的ValueError。
"""

print("=== 数字平方计算器 ===")

# 为了演示方便，这里用模拟输入代替 input()
# 实际使用时可以取消注释下面的 while 循环版本

# --- 模拟版本（直接运行可看结果）---
test_inputs = ["abc", "3.14", "7"]
for test_input in test_inputs:
    try:
        number = int(test_input)
        print(f"✅ {number} 的平方 = {number ** 2}")
    except ValueError:
        print(f'❌ 输入错误！"{test_input}"不是一个有效的整数，请重新输入。')

# --- 交互版本（取消注释后可与用户交互）---
# while True:
#     user_input = input("请输入一个整数: ")
#     try:
#         number = int(user_input)
#         print(f"✅ {number} 的平方 = {number ** 2}")
#         break  # 输入正确，退出循环
#     except ValueError:
#         print(f'❌ 输入错误！"{user_input}"不是一个有效的整数，请重新输入。')
