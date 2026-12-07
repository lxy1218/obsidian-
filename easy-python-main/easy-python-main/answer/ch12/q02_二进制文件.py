"""
第12章 文件操作 - 练习2：二进制文件（参考答案）
"""

import os

# 魔数字典：文件类型 -> 魔数字节
magic_numbers = {
    'PNG':  b'\x89PNG',
    'JPEG': b'\xff\xd8\xff',
    'PDF':  b'%PDF',
    'ZIP':  b'PK',
    'GIF':  b'GIF8',
}

def detect_file_type(filepath):
    """用rb模式读取文件前8个字节，匹配魔数判断文件类型"""
    with open(filepath, 'rb') as f:
        header = f.read(8)

    for file_type, magic in magic_numbers.items():
        if header[:len(magic)] == magic:
            return file_type
    return '未知'

# --- 创建测试文件 ---
test_dir = '__test_binary_tmp'
os.makedirs(test_dir, exist_ok=True)

test_files = {
    'test_file.png': b'\x89PNG\r\n\x1a\n\x00\x00',
    'test_file.jpg': b'\xff\xd8\xff\xe0\x00\x10JFIF',
    'test_file.pdf': b'%PDF-1.4 some content',
    'test_file.zip': b'PK\x03\x04extra_data_here',
    'test_file.dat': b'\x00\x01\x02\x03unknown',
}

for name, content in test_files.items():
    path = os.path.join(test_dir, name)
    with open(path, 'wb') as f:
        f.write(content)

# --- 检测文件类型 ---
print("=== 二进制文件类型检测 ===")
for name in test_files:
    path = os.path.join(test_dir, name)
    file_type = detect_file_type(path)
    print(f"{name} -> 检测为 {file_type} 文件")

# --- 清理测试文件 ---
for name in test_files:
    os.remove(os.path.join(test_dir, name))
os.rmdir(test_dir)
print("\n测试文件已清理完毕")
