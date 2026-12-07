"""
第8章 函数进阶 - 练习23：深拷贝
知识点：copy.deepcopy() 深拷贝，完全独立的副本
"""

import copy

# 1. 创建嵌套列表
original = [[1, 2], [3, 4], [5, 6]]

# 2. 浅拷贝和深拷贝
shallow = copy.copy(original)
deep = copy.deepcopy(original)

# 3. 修改 original 的嵌套元素
original[0][0] = 99

# 4. 对比
print("=== 修改 original[0][0] = 99 ===")
print(f"original: {original}")
print(f"shallow:  {shallow}  ← 浅拷贝跟着变了")
print(f"deep:     {deep}   ← 深拷贝没变！")

# 5. id 对比
print("=== id 对比 ===")
print(f"original[0] 的 id 与 shallow[0] 相同: {id(original[0]) == id(shallow[0])}")
print(f"original[0] 的 id 与 deep[0] 相同: {id(original[0]) == id(deep[0])}  ← 完全独立")
