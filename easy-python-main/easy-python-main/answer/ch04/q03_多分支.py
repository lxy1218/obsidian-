"""
第4章 流程控制语句 - 练习3：快递费计算（参考答案）
"""

# 获取用户输入的距离
distance = float(input("请输入寄送距离（公里）："))

# 根据距离计算运费
if distance <= 0:
    print("❌ 距离无效，请输入正数！")
elif distance <= 5:
    fee = 8
    print(f"📦 寄送距离：{distance:.2f} 公里")
    print(f"💰 运费：{fee:.2f} 元")
elif distance <= 15:
    fee = 12
    print(f"📦 寄送距离：{distance:.2f} 公里")
    print(f"💰 运费：{fee:.2f} 元")
elif distance <= 30:
    fee = 20
    print(f"📦 寄送距离：{distance:.2f} 公里")
    print(f"💰 运费：{fee:.2f} 元")
else:
    fee = 20 + (distance - 30) * 1
    print(f"📦 寄送距离：{distance:.2f} 公里")
    print(f"💰 运费：{fee:.2f} 元")
