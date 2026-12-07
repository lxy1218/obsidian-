"""
第8章 函数进阶 - 练习23：深拷贝
知识点：copy.deepcopy() 深拷贝，完全独立的副本

题目描述：
    深拷贝会递归地拷贝所有嵌套对象，创建完全独立的副本。

    1. 导入 copy 模块
    2. 创建嵌套列表：original = [[1, 2], [3, 4], [5, 6]]
    3. 分别创建浅拷贝和深拷贝：
       shallow = copy.copy(original)
       deep = copy.deepcopy(original)
    4. 修改 original 的嵌套元素：original[0][0] = 99
    5. 对比三个列表的值，观察：
       - shallow 的嵌套元素也变了（浅拷贝）
       - deep 的嵌套元素没变（深拷贝）
    6. 验证深拷贝的嵌套元素 id 也不同

预期输出示例：
    === 修改 original[0][0] = 99 ===
    original: [[99, 2], [3, 4], [5, 6]]
    shallow:  [[99, 2], [3, 4], [5, 6]]  ← 浅拷贝跟着变了
    deep:     [[1, 2], [3, 4], [5, 6]]   ← 深拷贝没变！
    === id 对比 ===
    original[0] 的 id 与 shallow[0] 相同: True
    original[0] 的 id 与 deep[0] 相同: False  ← 完全独立
"""

# TODO: 你的代码写在这里
