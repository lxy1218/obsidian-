"""
第9章 错误与异常 - 练习11：异常传递机制
知识点：异常的向上传递（冒泡），调用链中的异常处理

题目描述：
    写三层函数调用链，在最内层抛出异常，在最外层捕获。
"""


# 最内层：检查库存
def check_stock(item):
    """检查菜品库存（最内层函数）"""
    sold_out = ["珍珠奶茶", "烤冷面", "章鱼小丸子"]
    print(f"    检查库存...", end=" ")
    if item in sold_out:
        raise ValueError(f"{item}已售罄")
    print("✅")


# 中间层：创建订单
def create_order(item, quantity):
    """创建订单（中间层函数）"""
    if quantity <= 0:
        raise ValueError("数量必须大于0")
    print(f"    创建订单...", end=" ")
    check_stock(item)  # 调用最内层，异常可能从这里传递上来
    print("    创建订单... ✅")


# 最外层：下单入口
def place_order(item, quantity):
    """下单（最外层函数）—— 在这里统一捕获异常"""
    print(f"下单: {item} x {quantity}")
    try:
        create_order(item, quantity)
        print(f"  ✅ 下单成功！{item} x {quantity}")
    except ValueError as e:
        print(f"  ❌ 下单失败: {e}")


print("=== 外卖下单系统 ===\n")

# 测试1: 正常下单
place_order("红烧牛肉面", 2)
print()

# 测试2: 库存不足（异常从 check_stock → create_order → place_order 传递）
place_order("珍珠奶茶", 1)
print()

# 测试3: 数量错误（异常从 create_order → place_order 传递）
place_order("炒饭", -1)
print()

# 总结
print("=" * 50)
print("💡 异常传递机制：")
print("  check_stock() 抛出异常")
print("      ↓ 传递")
print("  create_order() 没有处理，继续传递")
print("      ↓ 传递")
print("  place_order() 的 try-except 捕获并处理")
print()
print("如果所有层都不处理，异常就会一直冒泡到程序顶层，导致程序崩溃！")
