"""
第6章 数据容器 - 练习42：数据容器通用操作
知识点：len、max、min、sorted、sum等通用操作
"""

# 准备数据
my_list = [3, 1, 4, 1, 5, 9]
my_tuple = (3, 1, 4, 1, 5, 9)
my_str = "hello"
my_set = {1, 3, 4, 5, 9}
my_dict = {'a': 1, 'b': 2, 'c': 3}

print("=== 准备数据 ===")
print(f"列表: {my_list}")
print(f"元组: {my_tuple}")
print(f'字符串: "{my_str}"')
print(f"集合: {my_set}")
print(f"字典: {my_dict}")

# 1. len()
print("\n=== len() ===")
print(f"列表长度: {len(my_list)}")
print(f"字符串长度: {len(my_str)}")
print(f"字典长度: {len(my_dict)}")

# 2. max()/min()
print("\n=== max()/min() ===")
print(f"列表最大值: {max(my_list)}, 最小值: {min(my_list)}")
print(f"字符串最大字符: {max(my_str)}, 最小字符: {min(my_str)}")

# 3. sorted()
print("\n=== sorted() ===")
print(f"列表排序: {sorted(my_list)}")
print(f"字符串排序: {sorted(my_str)}")
print(f"倒序排序: {sorted(my_list, reverse=True)}")

# 4. sum()
print("\n=== sum() ===")
print(f"列表求和: {sum(my_list)}")
print(f"集合求和: {sum(my_set)}")

# 5. 类型转换
print("\n=== 类型转换 ===")
print(f"列表→元组: {tuple(my_list)}")
print(f"列表→集合: {set(my_list)}")
print(f"字符串→列表: {list(my_str)}")

# 6. enumerate()
print("\n=== enumerate() ===")
for i, ch in enumerate(my_str):
    print(f"下标{i}: {ch}")
