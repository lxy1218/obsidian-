"""
第6章 数据容器 - 练习21：字符串概述
知识点：单引号、双引号、三引号创建字符串
"""

# 1. 单引号字符串（包含双引号）
print("=== 单引号字符串 ===")
s1 = '他说"你好，世界！"'
print(s1)

# 2. 双引号字符串（包含单引号）
print("\n=== 双引号字符串 ===")
s2 = "It's a beautiful day"
print(s2)

# 3. 三引号字符串（多行）
print("\n=== 三引号字符串 ===")
poem = """静夜思
床前明月光，
疑是地上霜。
举头望明月，
低头思故乡。"""
print(poem)

# 4. 转义字符
print("\n=== 转义字符 ===")
print("姓名\t年龄\t城市")
print("张三\t18\t北京")

# 5. 原始字符串
print("\n=== 原始字符串 ===")
path = r"C:\Users\student\Documents\python"
print(path)
