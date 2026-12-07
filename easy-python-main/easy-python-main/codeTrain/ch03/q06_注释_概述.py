"""
第3章 Python核心基础 - 练习6：注释概述
知识点：为代码添加合适的注释

题目描述：
下面有一段没有任何注释的代码，虽然能运行，但不容易理解。
请为每个关键步骤添加合适的注释，让代码更易读。

要求：
1. 为每个逻辑段落添加注释，说明这段代码在做什么
2. 注释要简洁明了，不要废话
3. 不要修改代码本身，只添加注释
"""

# TODO: 为下面的代码添加合适的注释（不要修改代码，只加注释）

price = 68
count = 3
total = price * count

discount_rate = 0.85
final_price = total * discount_rate

membership = True
if membership:
    final_price = final_price - 5

print(f"单价：{price}元")
print(f"数量：{count}件")
print(f"原价总计：{total}元")
print(f"折后价格：{final_price}元")
print(f"您节省了：{total - final_price}元")
