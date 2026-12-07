"""
第3章 Python核心基础 - 练习8：单行注释（参考答案）
"""

# 人体正常体温（摄氏度）
celsius_body = 37.0
# 将体温从摄氏转换为华氏：华氏 = 摄氏 × 9/5 + 32
fahrenheit_body = celsius_body * 9 / 5 + 32

# 输入一个华氏温度值
fahrenheit_input = 100
# 将华氏转换为摄氏：摄氏 = (华氏 - 32) × 5/9
celsius_result = (fahrenheit_input - 32) * 5 / 9

# 水的沸点（摄氏100度）
boiling_c = 100
# 转换水的沸点为华氏温度
boiling_f = boiling_c * 9 / 5 + 32

# 绝对零度（理论上最低温度）
absolute_zero_c = -273.15
# 将绝对零度转为华氏
absolute_zero_f = absolute_zero_c * 9 / 5 + 32

# 输出所有转换结果
print("=== 温度转换器 ===")
print(f"{celsius_body}°C = {fahrenheit_body}°F")
print(f"{fahrenheit_input}°F = {round(celsius_result, 2)}°C")
print(f"水的沸点：{boiling_c}°C = {boiling_f}°F")
print(f"绝对零度：{absolute_zero_c}°C = {round(absolute_zero_f, 2)}°F")
