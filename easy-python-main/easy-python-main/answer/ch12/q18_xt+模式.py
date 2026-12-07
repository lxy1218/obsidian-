"""
第12章 文件操作 - 练习18：xt+模式（参考答案）
"""

import os

test_file = '__test_xt_plus.txt'

# 确保测试文件不存在
if os.path.exists(test_file):
    os.remove(test_file)

# === x+ 创建并写入 ===
print("=== x+ 创建并写入 ===")
with open(test_file, 'x+', encoding='utf-8') as f:
    f.write('独占创建模式测试\n')

    # seek(0) 回到开头读取
    f.seek(0)
    content = f.read().strip()
    print(f"写入成功，内容: {content}")

    # 追加更多内容
    f.write('追加的第二行\n')

    # 再次 seek(0) 读取全部
    f.seek(0)
    all_content = f.read()
    print(f"\n=== 追加并重读 ===")
    print(f"全部内容:")
    print(all_content)

# === 再次用 x+ 打开同一文件 ===
print("=== 再次x+打开 ===")
try:
    with open(test_file, 'x+', encoding='utf-8') as f:
        f.write('不应该执行到这里\n')
except FileExistsError:
    print("FileExistsError: 文件已存在，无法重复创建")

# 清理
os.remove(test_file)
print("\n测试文件已清理")
