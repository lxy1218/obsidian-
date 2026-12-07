"""
第3章 Python核心基础 - 练习7：注释的作用（参考答案）
"""

print("===== 购物清单 =====")
apple = 12
milk = 35
# bread = "十五"  # 问题：bread赋值为字符串，后面参与数学运算会报TypeError
print(f"苹果：{apple}元")
print(f"牛奶：{milk}元")
# print(f"面包：{bread}元")  # 问题：bread已被注释，这行引用了不存在的变量
print("-----")
# total = apple + milk + bread  # 问题：bread是字符串不能和数字相加
total = apple + milk
# chocolate =   # 问题：赋值语句不完整，缺少右侧的值，语法错误
print(f"总计花费：{total}元")
