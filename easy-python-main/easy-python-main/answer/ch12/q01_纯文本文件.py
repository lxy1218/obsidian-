"""
第12章 文件操作 - 练习1：纯文本文件（参考答案）
"""

import os

# 文本文件扩展名
text_exts = {'.txt', '.py', '.csv', '.json', '.html', '.md', '.xml', '.css', '.js'}

# 二进制文件扩展名
binary_exts = {'.jpg', '.png', '.exe', '.zip', '.docx', '.mp3', '.pdf', '.gif'}

def is_text_file(filename):
    """根据扩展名判断文件是否为纯文本文件"""
    _, ext = os.path.splitext(filename)
    ext = ext.lower()
    if ext in text_exts:
        return True
    elif ext in binary_exts:
        return False
    else:
        return None  # 未知类型

# 测试文件名
test_files = [
    'hello.txt', 'photo.jpg', 'script.py',
    'data.csv', 'music.mp3', 'notes.md',
    'page.html', 'app.exe', 'archive.zip',
]

print("=== 文件类型判断 ===")
for f in test_files:
    result = is_text_file(f)
    if result is True:
        print(f"'{f}'".ljust(20) + "-> 纯文本文件 ✓")
    elif result is False:
        print(f"'{f}'".ljust(20) + "-> 二进制文件 ✗")
    else:
        print(f"'{f}'".ljust(20) + "-> 未知类型 ?")
