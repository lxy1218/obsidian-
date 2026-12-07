"""
第12章 文件操作 - 练习15：flush方法（参考答案）
"""

import os

test_file = '__test_flush.txt'

# === flush 演示 ===
print("=== flush演示 ===")
f = open(test_file, 'w', encoding='utf-8')
f.write('Hello, flush test!\n')

# 写入但未 flush，用 os.path.getsize 查看文件大小
size_before = os.path.getsize(test_file)
print(f"写入但未flush，文件大小: {size_before} 字节")

# 调用 flush
f.flush()
size_after = os.path.getsize(test_file)
print(f"调用flush后，文件大小: {size_after} 字节")
f.close()

# === 模拟实时日志 ===
print("\n=== 实时日志 ===")
log_file = '__test_flush_log.txt'

with open(log_file, 'w', encoding='utf-8') as f:
    logs = [
        '[日志1] 正在处理...',
        '[日志2] 处理中...',
        '[日志3] 处理完成!',
    ]
    for log in logs:
        f.write(log + '\n')
        f.flush()  # 每条日志立刻写入磁盘
        # 验证：此时文件中已有数据
        current_size = os.path.getsize(log_file)
        print(f"{log}  (已flush, 文件大小: {current_size}字节)")

# 读取验证
print("\n=== 日志内容 ===")
with open(log_file, 'r', encoding='utf-8') as f:
    print(f.read())

# 清理
os.remove(test_file)
os.remove(log_file)
print("测试文件已清理")
