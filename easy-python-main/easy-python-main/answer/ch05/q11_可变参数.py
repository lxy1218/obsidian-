"""
第5章 函数入门 - 练习11：可变参数（参考答案）
"""


def order_food(table_no, *dishes, **options):
    """
    点菜系统
    table_no: 桌号
    *dishes: 任意数量的菜名
    **options: 额外配置（辣度、备注等）
    """
    print(f"🍽️ {table_no}号桌 点餐单：")
    for i, dish in enumerate(dishes, 1):
        print(f"  {i}. {dish}")

    if options:
        print("📝 备注信息：")
        for key, value in options.items():
            print(f"  - {key}: {value}")
    else:
        print("📝 无额外备注")
    print()


# 点三道菜 + 备注
order_food(3, "宫保鸡丁", "麻婆豆腐", "清炒时蔬", spicy="中辣", note="不要香菜")

# 点两道菜，无备注
order_food(5, "红烧肉", "酸菜鱼")

# 只点一道菜 + 多个备注
order_food(8, "火锅", spicy="变态辣", note="多加毛肚", drink="王老吉x3")
