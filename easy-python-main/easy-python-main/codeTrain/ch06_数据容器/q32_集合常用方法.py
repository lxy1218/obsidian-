"""
第6章 数据容器 - 练习32：集合常用方法
知识点：add、remove、discard、pop、clear

题目描述：
    练习集合的常用方法：
    1. add()：向集合添加单个元素
    2. remove()：删除指定元素（不存在会报错），用try捕获
    3. discard()：删除指定元素（不存在不报错）
    4. pop()：随机删除一个元素并返回
    5. clear()：清空集合
    6. copy()：复制集合
    7. 比较 remove 和 discard 的区别

预期输出示例：
    === add() ===
    添加前: {1, 2, 3}
    添加4后: {1, 2, 3, 4}

    === remove() vs discard() ===
    remove存在的元素: 正常删除
    remove不存在的元素: KeyError!
    discard不存在的元素: 不报错，集合不变

    === pop() ===
    弹出的元素: 1
    剩余: {2, 3, 4}

    === clear() ===
    清空前: {2, 3, 4}
    清空后: set()

    === copy() ===
    原集合和副本是不同对象: True
"""

# TODO: 你的代码写在这里
