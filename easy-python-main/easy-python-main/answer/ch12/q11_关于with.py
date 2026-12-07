"""
第12章 文件操作 - 练习11：关于with（参考答案）
"""

import os

test_file1 = '__test_with_1.txt'
test_file2 = '__test_with_2.txt'
test_file3 = '__test_with_3.txt'

# === 方式1：手动 close ===
print("=== 方式1：手动close ===")
f = open(test_file1, 'w', encoding='utf-8')
f.write('手动close方式\n')
f.close()
print(f"写入完成，文件已关闭: {f.closed}")

# === 方式2：try-finally ===
print("\n=== 方式2：try-finally ===")
f = open(test_file2, 'w', encoding='utf-8')
try:
    f.write('try-finally方式\n')
finally:
    f.close()
print(f"写入完成，文件已关闭: {f.closed}")

# === 方式3：with 语句（推荐！） ===
print("\n=== 方式3：with语句 ===")
with open(test_file3, 'w', encoding='utf-8') as f:
    f.write('with语句方式\n')
    print(f"with块内，文件已关闭: {f.closed}")
print(f"with块外，文件已关闭: {f.closed}")

# === 小结 ===
print("\n=== 三种方式对比 ===")
print("手动close   → 简单但容易忘记，出异常时文件不会关闭")
print("try-finally → 安全但代码冗长")
print("with语句    → 简洁又安全，推荐使用！")

# 清理
for f_name in [test_file1, test_file2, test_file3]:
    os.remove(f_name)
print("\n测试文件已清理")
