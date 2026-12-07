"""
第3章 Python核心基础 - 练习11：字符编码概述（参考答案）
"""

# 打印常见字符的编码值
print("===== 常见字符编码 =====")
print(f"'A' 的编码值：{ord('A')}")
print(f"'Z' 的编码值：{ord('Z')}")
print(f"'a' 的编码值：{ord('a')}")
print(f"'z' 的编码值：{ord('z')}")
print(f"'0' 的编码值：{ord('0')}")

# 用循环打印A-Z所有大写字母及其编码值
print("===== A-Z编码表 =====")
for i in range(26):
    char = chr(65 + i)
    code = 65 + i
    print(f"{char}={code}", end="  ")
print()  # 换行

# 用chr()打印一些有趣的字符
print("===== 有趣的字符 =====")
print(f"9733 → {chr(9733)}")
print(f"9829 → {chr(9829)}")
print(f"9824 → {chr(9824)}")
print(f"9827 → {chr(9827)}")
print(f"9830 → {chr(9830)}")

# 打印名字每个字的编码值
print("===== 名字编码 =====")
name = "小明"
for char in name:
    print(f"'{char}' 的编码值：{ord(char)}")
