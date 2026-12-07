"""
第4章 流程控制语句 - 练习6：元音字母统计（参考答案）
"""

# 获取用户输入
text = input("请输入一段英文：")

# 定义元音字母和计数器
vowels = "aeiou"
total_count = 0
# 用字典记录每个元音出现的次数
vowel_counts = {"a": 0, "e": 0, "i": 0, "o": 0, "u": 0}

# 遍历字符串中的每个字符
for char in text:
    if char.lower() in vowels:
        total_count += 1
        vowel_counts[char.lower()] += 1

# 打印统计结果
print(f"\n📊 元音字母统计结果：")
print(f"总共有 {total_count} 个元音字母")
for v in vowels:
    print(f"  {v} 出现了 {vowel_counts[v]} 次")
