"""
第3章 Python核心基础 - 练习16：浮点型（参考答案）
"""

# 体验浮点数精度问题
print("===== 浮点数精度陷阱 =====")
print(f"0.1 + 0.2 = {0.1 + 0.2}   ← 惊不惊喜？")
print(f"修正后：0.1 + 0.2 = {round(0.1 + 0.2, 1)}          ← 这才对嘛")

# 模拟超市收银
print("===== 超市收银台 =====")

# 商品信息
apple_price = 3.5
apple_count = 3
apple_total = round(apple_price * apple_count, 2)

milk_price = 6.8
milk_count = 2
milk_total = round(milk_price * milk_count, 2)

bread_price = 4.5
bread_count = 1
bread_total = round(bread_price * bread_count, 2)

# 打印购物清单
print(f"苹果 {apple_price}元 × {apple_count} = {apple_total}元")
print(f"牛奶 {milk_price}元 × {milk_count} = {milk_total}元")
print(f"面包 {bread_price}元 × {bread_count} = {bread_total}元")
print("-----------------------")

# 计算总价和找零
total = round(apple_total + milk_total + bread_total, 2)
payment = 50.0
change = round(payment - total, 2)

print(f"总计：{total}元")
print(f"收款：{payment}元")
print(f"找零：{change}元")
