"""
第6章 数据容器 - 练习40：字典循环遍历
知识点：遍历字典、统计字符出现次数
"""

# 准备数据
scores = {"语文": 92, "数学": 88, "英语": 95}

# 1. 遍历键
print("=== 遍历键 ===")
for key in scores:
    print(f"科目: {key}")

# 2. 遍历值
print("\n=== 遍历值 ===")
for value in scores.values():
    print(f"分数: {value}")

# 3. 遍历键值对
print("\n=== 遍历键值对 ===")
for key, value in scores.items():
    print(f"{key}: {value}分")

# 4. 字符频率统计
print("\n=== 字符频率统计 ===")
text = "hello world python"
print(f"待统计字符串: {text}")

char_count = {}
for ch in text:
    if ch == ' ':
        continue
    char_count[ch] = char_count.get(ch, 0) + 1

for ch, count in char_count.items():
    print(f"{ch}: {count}次")

# 5. 找出出现最多的字符
max_char = max(char_count, key=char_count.get)
print(f"\n出现最多的字符: '{max_char}'，出现了 {char_count[max_char]} 次")
