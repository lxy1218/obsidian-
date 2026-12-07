"""
第8章 函数进阶 - 练习22：浅拷贝
知识点：copy() 浅拷贝，嵌套对象仍然共享引用

题目描述：
    浅拷贝创建一个新对象，但嵌套对象仍然是引用。

    1. 创建一个嵌套列表：
       original = [[1, 2], [3, 4], [5, 6]]
    2. 用 copy() 进行浅拷贝：shallow = original.copy()
    3. 验证 original 和 shallow 的 id 不同（是新对象）
    4. 修改 shallow 的第一层：shallow.append([7, 8])
       观察 original 不受影响
    5. 修改 shallow 的嵌套元素：shallow[0][0] = 99
       观察 original 的嵌套元素也被修改了！
    6. 用注释解释浅拷贝的行为

预期输出示例：
    === 浅拷贝 ===
    original 和 shallow 是同一个对象？False
    === 修改第一层 ===
    shallow 添加 [7, 8]
    shallow: [[1, 2], [3, 4], [5, 6], [7, 8]]
    original: [[1, 2], [3, 4], [5, 6]]  ← 不受影响
    === 修改嵌套元素 ===
    shallow[0][0] = 99
    shallow: [[99, 2], [3, 4], [5, 6], [7, 8]]
    original: [[99, 2], [3, 4], [5, 6]]  ← 嵌套元素也变了！
"""

# TODO: 你的代码写在这里
