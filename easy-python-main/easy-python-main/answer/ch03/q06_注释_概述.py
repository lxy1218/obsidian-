"""
第3章 Python核心基础 - 练习6：注释概述（参考答案）
"""

# 定义商品单价和购买数量，计算原价总计
price = 68
count = 3
total = price * count

# 设置折扣率（85折），计算折后价格
discount_rate = 0.85
final_price = total * discount_rate

# 判断是否为会员，会员额外减5元
membership = True
if membership:
    final_price = final_price - 5

# 输出购物小票信息
print(f"单价：{price}元")
print(f"数量：{count}件")
print(f"原价总计：{total}元")
print(f"折后价格：{final_price}元")
print(f"您节省了：{total - final_price}元")
