"""
第6章 数据容器 - 练习44：数据容器总结
知识点：根据场景选择合适的容器类型
"""

# 场景一：一周温度（列表）
print("=== 场景一：一周温度（列表）===")
temps = [23, 25, 22, 28, 30, 27, 24]
print(f"温度: {temps}")
print(f"平均温度: {sum(temps)/len(temps):.2f}°C")
print(f"最高: {max(temps)}°C, 最低: {min(temps)}°C")

# 场景二：地理坐标（元组）
print("\n=== 场景二：地理坐标（元组）===")
beijing = (39.9, 116.4)
print(f"北京坐标: {beijing}")
try:
    beijing[0] = 40.0
except TypeError:
    print("坐标不可修改，数据安全！")

# 场景三：不重复单词（集合）
print("\n=== 场景三：不重复单词（集合）===")
article = "the cat sat on the mat and the cat saw the dog on the mat"
words = article.split()
unique_words = set(words)
print(f"文章单词数: {len(words)}")
print(f"不重复单词数: {len(unique_words)}")

# 场景四：学生成绩（字典）
print("\n=== 场景四：学生成绩（字典）===")
grades = {"张三": 92, "李四": 95, "王五": 88}
for name, score in grades.items():
    print(f"{name}: {score}分")
best = max(grades, key=grades.get)
print(f"最高分: {best} {grades[best]}分")

# 场景五：处理输入（字符串）
print("\n=== 场景五：处理输入（字符串）===")
user_input = "  Hello, World!  "
print(f'原输入: "{user_input}"')
cleaned = user_input.strip().lower()
print(f'处理后: "{cleaned}"')

# 对比总结表
print("\n=== 容器对比总结 ===")
header = f"{'容器':<6}{'有序':<6}{'可变':<6}{'重复':<6}{'场景'}"
print(header)
print("-" * 40)
print(f"{'列表':<6}{'✓':<6}{'✓':<6}{'✓':<6}有序可变数据")
print(f"{'元组':<6}{'✓':<6}{'✗':<6}{'✓':<6}不可变数据")
print(f"{'字符串':<5} {'✓':<6}{'✗':<6}{'✓':<6}文本处理")
print(f"{'集合':<6}{'✗':<6}{'✓':<6}{'✗':<6}去重/集合运算")
print(f"{'字典':<6}{'✓':<6}{'✓':<6}{'键✗':<5} 键值映射")
