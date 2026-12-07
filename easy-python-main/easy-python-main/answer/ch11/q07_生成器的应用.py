"""
第11章 迭代器vs生成器 - 练习7：生成器的应用（参考答案）
"""

import os
import random
import tempfile

# 使用临时目录，避免污染工作目录
TEMP_DIR = tempfile.mkdtemp()

def create_fake_log(filename, n_lines=100):
    """创建模拟日志文件"""
    filepath = os.path.join(TEMP_DIR, filename)
    actions = [
        "登录系统", "查询数据", "修改密码", "上传文件",
        "下载报告", "删除记录", "ERROR: 数据库连接失败",
        "ERROR: 文件未找到", "ERROR: 权限不足", "退出系统"
    ]
    with open(filepath, 'w', encoding='utf-8') as f:
        for i in range(n_lines):
            hour = random.randint(0, 23)
            minute = random.randint(0, 59)
            second = random.randint(0, 59)
            user_id = random.randint(1, 100)
            action = random.choice(actions)
            line = f"[2024-01-15 {hour:02d}:{minute:02d}:{second:02d}] 用户{user_id:03d} 执行了 {action}\n"
            f.write(line)
    print(f"已创建模拟日志文件：{filename}（{n_lines}行）")
    return filepath


def read_lines(filename):
    """生成器：逐行读取文件（不一次性加载到内存）"""
    with open(filename, 'r', encoding='utf-8') as f:
        for line_num, line in enumerate(f, 1):
            yield line_num, line.strip()


def find_errors(filename):
    """用生成器逐行查找包含ERROR的行"""
    error_count = 0
    print("\n--- 用生成器逐行查找ERROR ---")
    for line_num, line in read_lines(filename):
        if "ERROR" in line:
            error_count += 1
            print(f"第{line_num}行: {line}")
    print(f"共找到 {error_count} 个错误")
    return error_count


# 创建测试文件
random.seed(42)  # 固定随机种子，结果可重现
filepath = create_fake_log("fake_log.txt", 100)

# 用生成器查找错误
find_errors(filepath)

# 生成器的好处演示
print("\n--- 生成器的优势 ---")
print("如果文件有100万行：")
print("  readlines()：一次性把100万行全部加载到内存 💥")
print("  生成器方式：每次只在内存中保留1行 ✨")
print("  内存占用天差地别！")

# 用生成器做其他统计
print("\n--- 用生成器统计登录次数 ---")
login_count = sum(1 for _, line in read_lines(filepath) if "登录系统" in line)
print(f"共有 {login_count} 次登录操作")

# 清理临时文件
os.remove(filepath)
os.rmdir(TEMP_DIR)
print(f"\n临时文件已清理")
