"""
第3章 Python核心基础 - 练习30：综合题 - 智能单位换算器（参考答案）
"""

print("===== 智能单位换算器 =====")

# 获取用户输入
user_input = input("请输入数值和单位（如 100 cm）：")

# 分离数值和单位
parts = user_input.split()
value = float(parts[0])        # 将数值部分转为浮点数
unit = parts[1].lower()        # 单位统一转小写

# 根据单位进行换算
print("\n换算结果：")

if unit == "cm":
    # 厘米 → 米 → 千米
    m_value = value / 100
    km_value = value / 100000
    print(f"  {value} 厘米(cm)")
    print(f"  = {m_value} 米(m)")
    print(f"  = {km_value} 千米(km)")

elif unit == "m":
    # 米 → 厘米 → 千米
    cm_value = value * 100
    km_value = value / 1000
    print(f"  {value} 米(m)")
    print(f"  = {cm_value} 厘米(cm)")
    print(f"  = {km_value} 千米(km)")

elif unit == "km":
    # 千米 → 米 → 厘米
    m_value = value * 1000
    cm_value = value * 100000
    print(f"  {value} 千米(km)")
    print(f"  = {m_value} 米(m)")
    print(f"  = {cm_value} 厘米(cm)")

elif unit == "g":
    # 克 → 千克
    kg_value = value / 1000
    print(f"  {value} 克(g)")
    print(f"  = {kg_value} 千克(kg)")

elif unit == "kg":
    # 千克 → 克
    g_value = value * 1000
    print(f"  {value} 千克(kg)")
    print(f"  = {g_value} 克(g)")

elif unit == "c":
    # 摄氏 → 华氏
    f_value = round(value * 9 / 5 + 32, 2)
    print(f"  {value} 摄氏度(°C)")
    print(f"  = {f_value} 华氏度(°F)")

elif unit == "f":
    # 华氏 → 摄氏
    c_value = round((value - 32) * 5 / 9, 2)
    print(f"  {value} 华氏度(°F)")
    print(f"  = {c_value} 摄氏度(°C)")

else:
    print(f"  抱歉，不支持单位 '{unit}'")
    print("  支持的单位：cm, m, km, g, kg, C, F")
