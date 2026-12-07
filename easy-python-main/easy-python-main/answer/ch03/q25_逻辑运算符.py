"""
第3章 Python核心基础 - 练习25：逻辑运算符（参考答案）
"""

print("===== 游乐园入场检查 =====")

# 定义游客信息
name = "小明"
height = 135    # 身高cm
age = 9         # 年龄
has_vip = False # 是否有VIP卡

print(f"游客：{name}，身高{height}cm，年龄{age}岁")

# 判断过山车：身高>=140 AND 年龄>=10
can_roller_coaster = height >= 140 and age >= 10
if can_roller_coaster:
    print("过山车：✅ 可以坐")
else:
    print("过山车：❌ 不能坐（身高不够且年龄不够）")

# 判断碰碰车：身高>=120 OR 年龄>=8
can_bumper_car = height >= 120 or age >= 8
if can_bumper_car:
    print("碰碰车：✅ 可以坐")
else:
    print("碰碰车：❌ 不能坐")

# 判断旋转木马：NOT (年龄>60)
can_carousel = not (age > 60)
if can_carousel:
    print("旋转木马：✅ 可以坐")
else:
    print("旋转木马：❌ 不建议乘坐（年龄超过60岁）")

# 判断VIP通道：(年龄>=18 AND VIP卡) OR 年龄>=65
can_vip = (age >= 18 and has_vip) or age >= 65
if can_vip:
    print("VIP通道：✅ 可以走")
else:
    print("VIP通道：❌ 不能走")

# 再测试一位老年VIP游客
print("\n===== 再来一位游客 =====")
name2 = "王奶奶"
height2 = 155
age2 = 68
has_vip2 = False
print(f"游客：{name2}，身高{height2}cm，年龄{age2}岁")

print(f"过山车：{'✅ 可以坐' if height2 >= 140 and age2 >= 10 else '❌ 不能坐'}")
print(f"碰碰车：{'✅ 可以坐' if height2 >= 120 or age2 >= 8 else '❌ 不能坐'}")
print(f"旋转木马：{'✅ 可以坐' if not (age2 > 60) else '❌ 不建议乘坐'}")
print(f"VIP通道：{'✅ 可以走' if (age2 >= 18 and has_vip2) or age2 >= 65 else '❌ 不能走'}")
