"""
第3章 Python核心基础 - 练习19：为什么要类型转换（参考答案）
"""

print("===== 加法计算器的bug =====")

# 模拟用户输入（input返回字符串）
a = "10"
b = "20"

# 不转换直接加 → 字符串拼接
wrong_result = a + b
print(f'用户输入了：a = "{a}", b = "{b}"')
print(f"不转换直接加：{a} + {b} = {wrong_result}   ← 这是字符串拼接！")

# 转换后再加 → 正确的数学加法
right_result = int(a) + int(b)
print(f"转换后再加：{a} + {b} = {right_result}       ← 这才是数学加法！")

# 更多需要类型转换的场景
print("\n===== 更多类型转换的场景 =====")

# 场景1：数字和字符串不能直接拼接
age = 18
# "我今年" + age + "岁"  # 这会报TypeError！
print("我今年" + str(age) + "岁")  # 需要把数字转成字符串

# 场景2：用f-string可以自动处理（推荐！）
print(f"我今年{age}岁")

# 场景3：浮点数转整数（去掉小数）
price = 9.99
print(f"价格{price}元，取整后为{int(price)}元")
