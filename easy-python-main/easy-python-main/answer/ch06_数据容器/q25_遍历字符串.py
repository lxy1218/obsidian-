"""
第6章 数据容器 - 练习25：遍历字符串
知识点：遍历字符串、字符分类统计
"""

text = "Hello 你好 World 2024 Python学习！"
print("=== 字符统计 ===")
print(f"待分析字符串: {text}")

# 初始化计数器
chinese = 0
english = 0
digit = 0
space = 0
other = 0

# 遍历并统计
print("\n逐个字符分析:")
for ch in text:
    if '\u4e00' <= ch <= '\u9fff':
        chinese += 1
        print(f"{ch} → 中文字符")
    elif ch.isalpha():
        english += 1
        print(f"{ch} → 英文字母")
    elif ch.isdigit():
        digit += 1
        print(f"{ch} → 数字")
    elif ch == ' ':
        space += 1
        print(f"' ' → 空格")
    else:
        other += 1
        print(f"{ch} → 其他字符")

# 打印统计结果
print("\n=== 统计结果 ===")
print(f"中文字符: {chinese} 个")
print(f"英文字母: {english} 个")
print(f"数字字符: {digit} 个")
print(f"空格字符: {space} 个")
print(f"其他字符: {other} 个")
print(f"总字符数: {len(text)} 个")
