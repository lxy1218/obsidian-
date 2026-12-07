"""
第8章 函数进阶 - 练习20：为什么要拷贝
知识点：直接赋值列表导致的"意外修改"问题
"""

# 1. 创建购物车
cart = ["苹果", "面包", "牛奶"]
print("=== 赋值前 ===")
print(f"cart: {cart}")

# 2. 直接赋值
my_cart = cart

# 3. 修改 my_cart
print("=== 赋值后修改 my_cart ===")
my_cart.append("薯片")
print("my_cart 添加了'薯片'")

# 4. 观察 cart 也被修改了
print(f"my_cart: {my_cart}")
print(f"cart:    {cart}  ← cart 也被修改了！")
print(f"它们是同一个对象吗？{id(cart) == id(my_cart)}")

# 解释：直接赋值只是创建了一个引用（别名），
# cart 和 my_cart 指向内存中同一个列表对象，
# 所以修改其中一个，另一个也会变。
# 如果想让两个列表互不影响，需要使用"拷贝"。
