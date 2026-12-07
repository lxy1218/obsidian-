"""
第11章 迭代器vs生成器 - 练习7：生成器的应用
知识点：用生成器实现"逐行读取大文件"的模拟（懒加载）

题目描述：
处理大文件时，不能把全部内容一次性加载到内存中。
生成器非常适合这种场景——每次只读一行，用完就丢。

请模拟一个大文件处理场景：

要求：
1. 定义函数 create_fake_log(filename, n_lines)，创建一个模拟日志文件（n_lines行）
2. 每行格式: "[2024-01-XX HH:MM:SS] 用户XXX 执行了 操作XXX"
3. 定义生成器函数 read_lines(filename)，用yield逐行产出文件内容（不一次性加载）
4. 定义函数 find_errors(filename)，用生成器查找包含"ERROR"的行
5. 对比两种方式的思路：readlines() 全部加载 vs 生成器逐行处理

预期输出示例：
已创建模拟日志文件：fake_log.txt（100行）

--- 用生成器逐行查找ERROR ---
第23行: [2024-01-15 14:23:01] 用户007 执行了 ERROR: 数据库连接失败
第67行: [2024-01-15 14:23:45] 用户042 执行了 ERROR: 文件未找到
共找到 2 个错误
"""

import os
import random

# TODO: 定义 create_fake_log 函数，创建模拟日志文件


# TODO: 定义生成器函数 read_lines，逐行yield文件内容


# TODO: 定义 find_errors 函数，利用生成器查找ERROR行


# TODO: 创建测试文件并查找错误

