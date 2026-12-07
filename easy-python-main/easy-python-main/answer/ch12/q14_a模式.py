"""
第12章 文件操作 - 练习14：a模式（参考答案）
"""

import os
from datetime import datetime
import time

test_file = '__test_a_mode.log'

# 确保从干净状态开始
if os.path.exists(test_file):
    os.remove(test_file)


def append_log(filename, message):
    """追加一条带时间戳的日志"""
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open(filename, 'a', encoding='utf-8') as f:
        f.write(f'[{timestamp}] {message}\n')


# === 追加多条日志 ===
print("=== 追加3条日志 ===")
messages = ['程序启动', '用户登录', '数据处理完成']
for msg in messages:
    append_log(test_file, msg)
    print(f"已追加: {msg}")

# === 读取全部日志 ===
print("\n=== 查看完整日志 ===")
with open(test_file, 'r', encoding='utf-8') as f:
    print(f.read())

# === 再追加几条 ===
append_log(test_file, '用户退出')
append_log(test_file, '程序关闭')

print("=== 追加后的完整日志 ===")
with open(test_file, 'r', encoding='utf-8') as f:
    print(f.read())

# 清理
os.remove(test_file)
print("测试文件已清理")
