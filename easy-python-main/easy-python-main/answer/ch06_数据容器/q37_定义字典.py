"""
第6章 数据容器 - 练习37：定义字典
知识点：三种方式创建字典
"""

# 1. 花括号方式
print("=== 方式1：花括号 ===")
d1 = {"姓名": "张三", "年龄": 18, "城市": "北京"}
print(d1)

# 2. dict()构造函数
print("\n=== 方式2：dict()构造函数 ===")
d2 = dict(name="zhangsan", age=18, city="beijing")
print(d2)

# 3. dict() + zip()
print("\n=== 方式3：dict() + zip() ===")
subjects = ["语文", "数学", "英语"]
scores = [92, 88, 95]
print(f"科目: {subjects}")
print(f"分数: {scores}")
d3 = dict(zip(subjects, scores))
print(f"成绩字典: {d3}")

# 4. 字典推导式
print("\n=== 方式4：字典推导式 ===")
squares = {x: x ** 2 for x in range(1, 6)}
print(f"平方字典: {squares}")

# 5. 空字典
print("\n=== 空字典 ===")
empty1 = {}
empty2 = dict()
print(f"{{}} 类型: {type(empty1)}")
print(f"dict() 类型: {type(empty2)}")
