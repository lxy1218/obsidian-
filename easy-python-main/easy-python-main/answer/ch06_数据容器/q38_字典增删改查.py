"""
第6章 数据容器 - 练习38：字典增删改查
知识点：字典的增删改查操作
"""

# 1. 初始化词典
dictionary = {"apple": "苹果", "banana": "香蕉", "cat": "猫"}
print("=== 初始词典 ===")
print(dictionary)

# 2. 查词
print("\n=== 查词 ===")
word = "apple"
print(f"{word} → {dictionary.get(word, '词典中没有这个词')}")
word = "dog"
print(f"{word} → {dictionary.get(word, '词典中没有这个词')}")

# 3. 添加新词
print("\n=== 添加新词 ===")
dictionary["dog"] = "狗"
print("添加 dog → 狗")
dictionary["elephant"] = "大象"
print("添加 elephant → 大象")

# 4. 修改释义
print("\n=== 修改释义 ===")
old_meaning = dictionary["cat"]
dictionary["cat"] = "猫咪"
print(f"cat: {old_meaning} → {dictionary['cat']}")

# 5. 删除词条
print("\n=== 删除词条 ===")
del dictionary["banana"]
print("删除 banana")

# 6. 最终词典
print("\n=== 最终词典 ===")
for word, meaning in dictionary.items():
    print(f"{word} → {meaning}")

# 7. 查词测试
print("\n=== 查词测试 ===")
test_words = ["apple", "hello", "cat"]
for word in test_words:
    result = dictionary.get(word, "未收录")
    print(f"请查询: {word} → {result}")
