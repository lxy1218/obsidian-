"""
第12章 文件操作 - 练习13：x模式
知识点：用x模式创建文件，处理已存在异常

题目描述：
x模式（exclusive creation）用于创建新文件：
- 如果文件不存在，创建并写入
- 如果文件已存在，抛出 FileExistsError 异常
- 比 w模式更安全，不会意外覆盖已有文件

请完成以下任务：
1. 用x模式创建一个新文件并写入内容
2. 再次用x模式打开同一文件，捕获 FileExistsError
3. 封装为函数 safe_create(filename, content)，若文件存在则提示而非覆盖
4. 清理测试文件

预期输出示例：
=== 第一次创建 ===
文件创建成功！

=== 第二次创建（已存在） ===
错误：文件 '__test_x_mode.txt' 已存在，不会覆盖

=== safe_create 函数测试 ===
文件 'new_file.txt' 创建成功
文件 'new_file.txt' 已存在，跳过
"""

import os

# TODO: 用 x 模式创建新文件


# TODO: 再次用 x 模式打开，捕获异常


# TODO: 封装 safe_create 函数


# TODO: 清理测试文件

