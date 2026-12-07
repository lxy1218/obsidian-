"""
第6章 数据容器 - 练习35：集合特点总结
知识点：集合特点验证
"""

# 1. 无序性
print("=== 无序性 ===")
s = {5, 3, 1, 4, 2}
print(f"集合: {s}（元素顺序不保证）")
print("注意：集合没有下标索引！")
try:
    _ = s[0]
except TypeError as e:
    print(f"尝试用下标访问: {e}")

# 2. 不重复性
print("\n=== 不重复性 ===")
s = {1, 2, 3}
print(f"添加前: {s}, 长度: {len(s)}")
s.add(1)
print(f"添加重复元素1后: {s}, 长度: {len(s)}")

# 3. 可变性
print("\n=== 可变性 ===")
s = {1, 2, 3}
s.add(4)
print(f"添加元素: 可以 ✓  → {s}")
s.discard(4)
print(f"删除元素: 可以 ✓  → {s}")

# 4. 元素类型限制
print("\n=== 元素类型限制 ===")
test_set = set()

test_set.add(42)
print("放入数字: 可以 ✓")

test_set.add("hello")
print("放入字符串: 可以 ✓")

test_set.add((1, 2))
print("放入元组: 可以 ✓")

try:
    test_set.add([1, 2])
except TypeError:
    print("放入列表: TypeError!")

# 5. 总结
print("\n=== 总结 ===")
print("集合特点：无序、不重复、可变")
print("适用场景：去重、成员判断、集合运算")
