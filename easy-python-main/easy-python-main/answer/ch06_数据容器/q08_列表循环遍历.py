"""
第6章 数据容器 - 练习8：列表循环遍历
知识点：while循环和for循环遍历列表
"""

menu = ["宫保鸡丁", "鱼香肉丝", "麻婆豆腐", "红烧排骨", "清炒时蔬"]

# while 循环遍历
print("=== while循环遍历 ===")
i = 0
while i < len(menu):
    print(f"{i + 1}. {menu[i]}")
    i += 1

# for 循环遍历
print("=== for循环遍历 ===")
for dish in menu:
    print(f"- {dish}")

# enumerate 遍历
print("=== enumerate遍历 ===")
for idx, dish in enumerate(menu, start=1):
    print(f"第{idx}道菜：{dish}")
