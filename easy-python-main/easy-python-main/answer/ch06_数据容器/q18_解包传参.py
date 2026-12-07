"""
第6章 数据容器 - 练习18：解包传参（参考答案）
知识点：元组解包、多变量赋值、函数传参
"""

# 1. 基本解包
print("=== 基本解包 ===")
info = ("张三", 18, "北京")
name, age, city = info
print(f"姓名: {name}, 年龄: {age}, 城市: {city}")

# 2. 交换变量
print("\n=== 交换变量 ===")
a, b = 10, 20
print(f"交换前: a={a}, b={b}")
a, b = b, a
print(f"交换后: a={a}, b={b}")

# 3. 星号解包
print("\n=== 星号解包 ===")
nums = (1, 2, 3, 4, 5)
first, *middle, last = nums
print(f"第一个: {first}, 最后一个: {last}, 中间: {middle}")

# 4. 函数传参
print("\n=== 函数传参 ===")


def show_product(name, price, count):
    """展示商品信息"""
    print(f"商品: {name}, 价格: {price}元, 数量: {count}个")


product = ("苹果", 5.5, 3)
show_product(*product)  # 用 * 解包元组作为参数传入
