"""
第8章 函数进阶 - 练习22：浅拷贝
知识点：copy() 浅拷贝，嵌套对象仍然共享引用
"""

# 1. 创建嵌套列表
original = [[1, 2], [3, 4], [5, 6]]

# 2. 浅拷贝
shallow = original.copy()

# 3. 验证是新对象
print("=== 浅拷贝 ===")
print(f"original 和 shallow 是同一个对象？{original is shallow}")

# 4. 修改第一层 —— original 不受影响
print("=== 修改第一层 ===")
shallow.append([7, 8])
print(f"shallow 添加 [7, 8]")
print(f"shallow: {shallow}")
print(f"original: {original}  ← 不受影响")

# 5. 修改嵌套元素 —— original 也被影响
print("=== 修改嵌套元素 ===")
shallow[0][0] = 99
print(f"shallow[0][0] = 99")
print(f"shallow: {shallow}")
print(f"original: {original}  ← 嵌套元素也变了！")

# 浅拷贝只拷贝了第一层，嵌套的子列表仍然是引用，
# 所以修改嵌套元素会影响原始列表。
