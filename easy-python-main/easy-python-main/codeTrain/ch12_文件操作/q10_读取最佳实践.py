"""
第12章 文件操作 - 练习10：读取最佳实践
知识点：用with+for最佳实践方式查找关键词

题目描述：
读取文件的最佳实践是 with + for 的组合：
    with open(filename, 'r') as f:
        for line in f:
            处理每一行

优点：
- with 自动关闭文件，不用手动 close
- for 逐行读取，不会一次性加载全部内容到内存
- 即使出错，文件也能被正确关闭

请完成以下任务：
1. 创建一个测试文件，写入一段包含"Python"关键词的文章
2. 用 with + for 最佳实践方式，查找包含"Python"的行
3. 打印匹配的行号和内容
4. 统计关键词出现的总次数
5. 清理测试文件

预期输出示例：
=== 搜索关键词: Python ===
第2行: Python is a great language.
第4行: I love Python programming.
第6行: Python can do many things.
关键词 'Python' 共出现 3 次
"""

import os

# TODO: 创建测试文件


# TODO: 用 with + for 查找包含关键词的行


# TODO: 打印结果


# TODO: 清理测试文件

