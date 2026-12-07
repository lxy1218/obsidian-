"""
第8章 函数进阶 - 练习29：什么是闭包
知识点：实现一个计数器闭包（每次调用 +1）
"""

# 1. 计数器闭包
print("=== 计数器闭包 ===")

def make_counter():
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count

    return counter

# 2. 创建两个独立计数器
c1 = make_counter()
c2 = make_counter()

# 3. 分别调用
print(f"c1: {c1()}")
print(f"c1: {c1()}")
print(f"c1: {c1()}")
print(f"c2: {c2()}")
print(f"c2: {c2()}")

# 4. 验证闭包
print("=== 验证闭包 ===")
print(f"c1 是闭包吗？ {c1.__closure__ is not None}")
print(f"c2 是闭包吗？ {c2.__closure__ is not None}")
print(f"c1 和 c2 是同一个对象吗？ {c1 is c2}")
