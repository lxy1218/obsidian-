"""
第6章 数据容器 - 练习32：集合常用方法
知识点：add、remove、discard、pop、clear
"""

# 1. add()
print("=== add() ===")
s = {1, 2, 3}
print(f"添加前: {s}")
s.add(4)
print(f"添加4后: {s}")

# 2. remove() vs discard()
print("\n=== remove() vs discard() ===")
s = {1, 2, 3, 4}

s.remove(1)
print("remove存在的元素: 正常删除")

try:
    s.remove(99)
except KeyError:
    print("remove不存在的元素: KeyError!")

s.discard(99)
print("discard不存在的元素: 不报错，集合不变")

# 3. pop()
print("\n=== pop() ===")
s = {1, 2, 3, 4}
popped = s.pop()
print(f"弹出的元素: {popped}")
print(f"剩余: {s}")

# 4. clear()
print("\n=== clear() ===")
print(f"清空前: {s}")
s.clear()
print(f"清空后: {s}")

# 5. copy()
print("\n=== copy() ===")
original = {1, 2, 3}
copied = original.copy()
print(f"原集合和副本是不同对象: {original is not copied}")
print(f"但内容相同: {original == copied}")
