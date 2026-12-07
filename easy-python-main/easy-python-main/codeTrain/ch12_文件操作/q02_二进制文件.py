"""
第12章 文件操作 - 练习2：二进制文件
知识点：用rb模式读取文件前几个字节，通过"魔数"判断文件类型

题目描述：
每种二进制文件的开头都有固定的"魔数"（Magic Number），例如：
- PNG文件以 b'\\x89PNG' 开头
- JPEG文件以 b'\\xff\\xd8\\xff' 开头
- PDF文件以 b'%PDF' 开头
- ZIP文件以 b'PK' 开头

请完成以下任务：
1. 定义魔数字典 magic_numbers，存储上述几种文件类型的魔数
2. 创建几个测试用的小文件（用wb模式写入对应的魔数+一些字节）
3. 定义函数 detect_file_type(filepath)，用rb模式读取文件前8个字节，匹配魔数
4. 测试并打印结果
5. 清理测试文件

预期输出示例：
test_file.png -> 检测为 PNG 文件
test_file.jpg -> 检测为 JPEG 文件
test_file.pdf -> 检测为 PDF 文件
test_file.dat -> 检测为 未知 文件
"""

# TODO: 定义魔数字典


# TODO: 创建测试文件（用wb模式写入魔数）


# TODO: 定义 detect_file_type 函数


# TODO: 测试并打印结果


# TODO: 清理测试文件

