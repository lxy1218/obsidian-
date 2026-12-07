"""
第6章 数据容器 - 练习31：集合增删改查
知识点：集合操作模拟选课系统
"""

# 1. 初始化课程
courses = {"Python", "Java", "数据库"}
print("=== 初始选课 ===")
print(f"已选课程: {courses}")

# 2. 添加课程
print("\n=== 添加课程 ===")
print('添加"前端开发"和"人工智能"')
courses.add("前端开发")
courses.add("人工智能")
print(f"已选课程: {courses}")

# 3. 重复添加
print("\n=== 重复添加 ===")
print('添加已有的"Python"...')
courses.add("Python")
print(f"已选课程不变: {courses}")

# 4. 退课
print("\n=== 退课 ===")
print('退掉"Java"')
courses.discard("Java")
print(f"已选课程: {courses}")

# 5. 查询
print("\n=== 查询课程 ===")
print(f'"Python"在已选课程中: {"Python" in courses}')

# 6. 随机退课
print("\n=== 随机退课 ===")
removed = courses.pop()
print(f"随机退掉了: {removed}")
print(f"最终选课: {courses}")
