"""
第3章 Python核心基础 - 练习14：查看数据类型（参考答案）
"""

# 待分类的数据
data_list = [42, "hello", 3.14, True, "Python", 0, 9.99, 100, ""]

# 遍历数据，用type()打印每个数据的类型和isinstance()判断
print("===== 数据分类机器人 =====")
for data in data_list:
    is_int = isinstance(data, int) and not isinstance(data, bool)
    print(f"数据: {str(data):<10} → 类型: {str(type(data)):<20} → 是整数? {is_int}")

# 用isinstance()统计各类型的数量（注意：bool是int的子类，需要排除）
print("===== 统计结果 =====")
int_count = 0
str_count = 0
float_count = 0

for data in data_list:
    if isinstance(data, bool):
        # bool是int的子类，需要先判断bool再判断int
        pass
    elif isinstance(data, int):
        int_count += 1
    elif isinstance(data, str):
        str_count += 1
    elif isinstance(data, float):
        float_count += 1

print(f"整数个数：{int_count}")
print(f"字符串个数：{str_count}")
print(f"浮点数个数：{float_count}")
