"""
第12章 文件操作 - 练习10：读取最佳实践（参考答案）
"""

import os

test_file = '__test_best_practice.txt'

# 创建测试文件
article = """编程语言有很多种。
Python is a great language.
很多人都在学习编程。
I love Python programming.
Java也是一门流行的语言。
Python can do many things.
让我们一起学习吧！
"""

with open(test_file, 'w', encoding='utf-8') as f:
    f.write(article)

# === 最佳实践：with + for 查找关键词 ===
keyword = 'Python'
print(f"=== 搜索关键词: {keyword} ===")

match_count = 0
with open(test_file, 'r', encoding='utf-8') as f:
    for line_num, line in enumerate(f, 1):
        if keyword in line:
            print(f"第{line_num}行: {line.strip()}")
            match_count += line.count(keyword)

print(f"关键词 '{keyword}' 共出现 {match_count} 次")

# 清理
os.remove(test_file)
print(f"\n测试文件已清理")
