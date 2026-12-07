"""
第12章 文件操作 - 练习13：x模式（参考答案）
"""

import os

test_file = '__test_x_mode.txt'

# 确保测试文件不存在
if os.path.exists(test_file):
    os.remove(test_file)

# === 第一次创建 ===
print("=== 第一次创建 ===")
with open(test_file, 'x', encoding='utf-8') as f:
    f.write('这是用x模式创建的文件\n')
    print("文件创建成功！")

# === 第二次创建（已存在） ===
print("\n=== 第二次创建（已存在） ===")
try:
    with open(test_file, 'x', encoding='utf-8') as f:
        f.write('尝试覆盖\n')
except FileExistsError:
    print(f"错误：文件 '{test_file}' 已存在，不会覆盖")


# === 封装 safe_create 函数 ===
def safe_create(filename, content):
    """安全创建文件，若已存在则不覆盖"""
    try:
        with open(filename, 'x', encoding='utf-8') as f:
            f.write(content)
        print(f"文件 '{filename}' 创建成功")
        return True
    except FileExistsError:
        print(f"文件 '{filename}' 已存在，跳过")
        return False


print("\n=== safe_create 函数测试 ===")
test_file2 = '__test_x_mode_2.txt'
safe_create(test_file2, '新文件内容\n')
safe_create(test_file2, '再次尝试\n')  # 应该提示已存在

# 清理
for f_name in [test_file, test_file2]:
    if os.path.exists(f_name):
        os.remove(f_name)
print("\n测试文件已清理")
