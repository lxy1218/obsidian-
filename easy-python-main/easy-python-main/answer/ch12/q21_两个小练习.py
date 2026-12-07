"""
第12章 文件操作 - 练习21：两个小练习（参考答案）
"""

import os
import string


# =====================
# 练习A：复制文件
# =====================
def copy_file(src, dst):
    """逐行复制文件"""
    with open(src, 'r', encoding='utf-8') as f_in:
        with open(dst, 'w', encoding='utf-8') as f_out:
            for line in f_in:
                f_out.write(line)


# 创建测试文件
src_file = '__test_copy_src.txt'
dst_file = '__test_copy_dst.txt'

with open(src_file, 'w', encoding='utf-8') as f:
    f.write('Python is great.\n')
    f.write('File operations are useful.\n')
    f.write('Practice makes perfect.\n')
    f.write('Keep learning every day.\n')
    f.write('Coding is fun!\n')

# 测试复制
print("=== 练习A：复制文件 ===")
copy_file(src_file, dst_file)
print("复制完成！")

# 验证
with open(src_file, 'r', encoding='utf-8') as f:
    src_lines = f.readlines()
with open(dst_file, 'r', encoding='utf-8') as f:
    dst_lines = f.readlines()

print(f"原文件: {len(src_lines)}行")
print(f"副本: {len(dst_lines)}行")
print(f"内容一致: {src_lines == dst_lines}")


# =====================
# 练习B：统计单词频率
# =====================
def word_frequency(filename):
    """统计文件中每个单词出现的次数"""
    freq = {}
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            # 去掉标点，转小写
            line = line.lower()
            for ch in string.punctuation:
                line = line.replace(ch, ' ')
            # 分割单词并计数
            for word in line.split():
                freq[word] = freq.get(word, 0) + 1
    return freq


# 创建测试文件
freq_file = '__test_word_freq.txt'
with open(freq_file, 'w', encoding='utf-8') as f:
    f.write('The Python programming language is great.\n')
    f.write('Python is easy to learn and the syntax is clean.\n')
    f.write('The community around Python is very active.\n')
    f.write('Many developers love the simplicity of Python.\n')
    f.write('A great language for beginners and experts.\n')

print("\n=== 练习B：统计单词频率 ===")
freq = word_frequency(freq_file)

# 按频率排序，取前5
sorted_freq = sorted(freq.items(), key=lambda x: x[1], reverse=True)
print("单词频率TOP5:")
for word, count in sorted_freq[:5]:
    print(f"  {repr(word).ljust(10)}: {count}次")

# 清理
os.remove(src_file)
os.remove(dst_file)
os.remove(freq_file)
print("\n测试文件已清理")
