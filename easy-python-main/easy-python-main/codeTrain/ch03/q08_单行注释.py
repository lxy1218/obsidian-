"""
第3章 Python核心基础 - 练习8：单行注释
知识点：用单行注释（#）为代码添加说明

题目描述：
下面是一个温度转换程序（华氏温度 ↔ 摄氏温度）。
请用单行注释为每一步操作添加清晰的说明。

转换公式：
- 摄氏 = (华氏 - 32) × 5/9
- 华氏 = 摄氏 × 9/5 + 32

要求：
1. 在每行代码上方或右侧添加单行注释
2. 注释要说明这行代码的目的，而不是简单翻译代码

预期输出示例：
=== 温度转换器 ===
37.0°C = 98.6°F
100°F = 37.78°C
水的沸点：100°C = 212.0°F
绝对零度：-273.15°C = -459.67°F
"""

# TODO: 为下面每行代码添加单行注释

celsius_body = 37.0
fahrenheit_body = celsius_body * 9 / 5 + 32

fahrenheit_input = 100
celsius_result = (fahrenheit_input - 32) * 5 / 9

boiling_c = 100
boiling_f = boiling_c * 9 / 5 + 32

absolute_zero_c = -273.15
absolute_zero_f = absolute_zero_c * 9 / 5 + 32

print("=== 温度转换器 ===")
print(f"{celsius_body}°C = {fahrenheit_body}°F")
print(f"{fahrenheit_input}°F = {round(celsius_result, 2)}°C")
print(f"水的沸点：{boiling_c}°C = {boiling_f}°F")
print(f"绝对零度：{absolute_zero_c}°C = {round(absolute_zero_f, 2)}°F")
