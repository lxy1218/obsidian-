"""
第3章 Python核心基础 - 练习27：代码中表示不同进制（参考答案）
"""

print("===== 不同进制写法 =====")

# 用 0b 定义二进制数
binary_num = 0b1010
print(f"二进制 0b1010 的十进制值：{binary_num}")

# 用 0o 定义八进制数
octal_num = 0o12
print(f"八进制 0o12 的十进制值：{octal_num}")

# 用 0x 定义十六进制数
hex_num = 0xa
print(f"十六进制 0xa 的十进制值：{hex_num}")

# 验证它们相等
print(f"它们都相等吗？{binary_num == octal_num == hex_num}")

# 用十六进制表示颜色（RGB）
print("\n===== 颜色代码（十六进制的应用）=====")
# 红色 #FF0000
red_r = 0xFF
red_g = 0x00
red_b = 0x00
print(f"红色 #FF0000 → R:{red_r} G:{red_g} B:{red_b}")

# 绿色 #00FF00
green_r = 0x00
green_g = 0xFF
green_b = 0x00
print(f"绿色 #00FF00 → R:{green_r} G:{green_g} B:{green_b}")

# 蓝色 #0000FF
blue_r = 0x00
blue_g = 0x00
blue_b = 0xFF
print(f"蓝色 #0000FF → R:{blue_r} G:{blue_g} B:{blue_b}")
