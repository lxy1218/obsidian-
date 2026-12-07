"""
第12章 文件操作 - 练习22：综合题 - 日记本程序（参考答案）
"""

import os
from datetime import date, timedelta


def write_diary(filename, diary_date, content):
    """追加一篇日记"""
    with open(filename, 'a', encoding='utf-8') as f:
        f.write(f'[{diary_date}] {content}\n')


def read_diary(filename):
    """读取并显示所有日记"""
    if not os.path.exists(filename):
        print("日记文件不存在")
        return
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    if content.strip():
        print(content)
    else:
        print("日记本是空的")


def search_diary(filename, keyword):
    """搜索包含关键词的日记条目"""
    if not os.path.exists(filename):
        print("日记文件不存在")
        return []
    results = []
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line and keyword in line:
                results.append(line)
    return results


def count_entries(filename):
    """统计日记条目总数"""
    if not os.path.exists(filename):
        return 0
    count = 0
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            if line.strip().startswith('['):
                count += 1
    return count


def export_diary(filename, export_path):
    """将日记导出到新文件（带编号）"""
    if not os.path.exists(filename):
        print("日记文件不存在")
        return
    with open(filename, 'r', encoding='utf-8') as f_in:
        with open(export_path, 'w', encoding='utf-8') as f_out:
            f_out.write("========== 我的日记 ==========\n\n")
            num = 0
            for line in f_in:
                line = line.strip()
                if line:
                    num += 1
                    f_out.write(f"第{num}篇: {line}\n")
            f_out.write(f"\n========== 共 {num} 篇 ==========\n")


# ========== 测试 ==========
diary_file = '__test_diary.txt'
export_file = '__test_diary_export.txt'

# 确保干净开始
if os.path.exists(diary_file):
    os.remove(diary_file)

# === 写日记 ===
print("=== 写日记 ===")
today = date.today()
entries = [
    (today - timedelta(days=2), "今天开始学Python，感觉很有趣！"),
    (today - timedelta(days=1), "学了列表和字典，做了几道练习题。"),
    (today, "今天学文件操作，写了一个日记本程序！"),
]
for d, content in entries:
    write_diary(diary_file, d, content)
    print(f"日记已保存 ✓")

# === 读日记 ===
print("\n=== 读日记 ===")
read_diary(diary_file)

# === 搜索 ===
keyword = 'Python'
print(f"=== 搜索 '{keyword}' ===")
results = search_diary(diary_file, keyword)
print(f"找到 {len(results)} 条相关日记:")
for r in results:
    print(r)

# === 统计 ===
print(f"\n=== 统计 ===")
total = count_entries(diary_file)
print(f"共有 {total} 篇日记")

# === 导出 ===
print(f"\n=== 导出 ===")
export_diary(diary_file, export_file)
print(f"日记已导出到 {export_file}")

# 查看导出内容
print("\n--- 导出文件内容 ---")
with open(export_file, 'r', encoding='utf-8') as f:
    print(f.read())

# 清理
os.remove(diary_file)
os.remove(export_file)
print("测试文件已清理")
