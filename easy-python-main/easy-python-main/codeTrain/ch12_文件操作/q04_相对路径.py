"""
第12章 文件操作 - 练习4：相对路径
知识点：用os.path.join()拼接相对路径

题目描述：
相对路径是相对于当前工作目录的路径，如 './data/file.txt' 或 '../config.json'
os.path.join() 能跨平台安全地拼接路径，自动处理分隔符。

请完成以下任务：
1. 用 os.path.join() 拼接 'data', 'input', 'file.txt' → 'data/input/file.txt'
2. 用 os.path.join() 拼接当前目录和子目录
3. 演示 os.path.join() 遇到绝对路径时的行为（会丢弃前面的部分）
4. 用 os.path.relpath() 获取两个路径之间的相对路径
5. 打印以上所有结果

预期输出示例：
拼接结果1: data/input/file.txt
拼接结果2: ./output/result.csv
绝对路径会截断: /tmp/test.txt
相对路径: ../../other_dir
"""

import os

# TODO: 用 os.path.join() 拼接多级目录


# TODO: 拼接当前目录和子目录


# TODO: 演示遇到绝对路径的行为


# TODO: 用 os.path.relpath() 获取相对路径

