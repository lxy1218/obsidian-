"""
第6章 数据容器 - 练习5：列表增删改查
知识点：列表的增删改查操作
"""

# 创建购物车
cart = ["牛奶", "面包", "鸡蛋"]
print(f"初始购物车: {cart}")

# 增：append 和 insert
cart.append("苹果")
print(f"添加苹果后: {cart}")

cart.insert(1, "酸奶")
print(f"插入酸奶后: {cart}")

# 查：index 和 in
pos = cart.index("面包")
print(f"面包的位置: 第{pos + 1}个(索引{pos})")
print(f"可乐在购物车中吗? {'可乐' in cart}")

# 改：通过索引赋值
egg_index = cart.index("鸡蛋")
cart[egg_index] = "土鸡蛋"
print(f"修改鸡蛋后: {cart}")

# 删：remove 和 pop
cart.remove("牛奶")
print(f"删除牛奶后: {cart}")

popped = cart.pop()
print(f"弹出的商品: {popped}")
print(f"最终购物车: {cart}")
