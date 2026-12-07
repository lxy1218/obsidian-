"""
第12章 文件操作 - 练习1：纯文本文件
知识点：了解常见文件扩展名，区分哪些是纯文本文件

题目描述：
纯文本文件是指内容全部由可读字符组成的文件，用记事本打开能正常显示。
常见的纯文本文件有：.txt、.py、.csv、.json、.html、.md 等
而 .jpg、.png、.exe、.zip、.docx 等则是二进制文件。

请完成以下任务：
1. 定义一个列表 extensions，包含以下扩展名：
   '.txt', '.py', '.jpg', '.csv', '.png', '.exe', '.json', '.zip', '.html', '.docx', '.md', '.mp3'
2. 定义两个集合 text_exts 和 binary_exts，手动分类哪些是文本文件，哪些是二进制文件
3. 定义函数 is_text_file(filename)，根据扩展名判断文件是否为纯文本文件
4. 测试几个文件名并打印结果

预期输出示例：
'hello.txt'    -> 纯文本文件 ✓
'photo.jpg'    -> 二进制文件 ✗
'script.py'    -> 纯文本文件 ✓
'data.csv'     -> 纯文本文件 ✓
'music.mp3'    -> 二进制文件 ✗
'notes.md'     -> 纯文本文件 ✓
"""

# TODO: 定义文本文件扩展名集合


# TODO: 定义二进制文件扩展名集合


# TODO: 定义 is_text_file 函数，用 os.path.splitext() 获取扩展名


# TODO: 测试多个文件名并打印结果

