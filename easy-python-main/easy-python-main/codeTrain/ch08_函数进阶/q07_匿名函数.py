"""
第8章 函数进阶 - 练习7：匿名函数
知识点：lambda 表达式、排序中的 key 参数

题目描述：
    lambda 是一种简洁的匿名函数写法，常用于排序的 key 参数。

    1. 用 lambda 按字符串长度排序：
       words = ["Python", "Go", "JavaScript", "C", "Rust", "Java"]
       按长度从短到长排序
    2. 用 lambda 按字典某个键排序：
       students = [
           {"name": "小明", "score": 92},
           {"name": "小红", "score": 88},
           {"name": "小刚", "score": 95},
           {"name": "小美", "score": 78},
       ]
       按成绩从高到低排序
    3. 用 lambda 做简单计算：
       定义 add = lambda x, y: x + y，调用并打印结果

预期输出示例：
    === 按长度排序 ===
    ['C', 'Go', 'Rust', 'Java', 'Python', 'JavaScript']
    === 按成绩排序（降序） ===
    小刚: 95分
    小明: 92分
    小红: 88分
    小美: 78分
    === lambda 计算 ===
    3 + 5 = 8
"""

# TODO: 你的代码写在这里
