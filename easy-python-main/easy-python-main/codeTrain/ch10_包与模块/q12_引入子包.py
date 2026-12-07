"""
第10章 模块与包 - 练习12：引入子包
知识点：多层嵌套的包结构，导入子包中的函数

题目描述：
    创建一个多层嵌套的包结构（可以用注释说明 + 实际创建）：

    school/
    ├── __init__.py
    ├── students/
    │   ├── __init__.py
    │   └── info.py          # 包含 get_student(name) 函数
    └── teachers/
        ├── __init__.py
        └── info.py          # 包含 get_teacher(name) 函数

    要求：
    1. 创建上述包结构（至少用注释说明每个文件的内容）
    2. 演示如何导入子包中的函数
    3. 展示绝对导入和相对导入的概念

预期输出示例：
    === 导入子包 ===
    from school.students.info import get_student
    学生信息: {'name': '小明', 'grade': '三年级'}

    from school.teachers.info import get_teacher
    老师信息: {'name': '王老师', 'subject': '数学'}
"""

# TODO: 你的代码写在这里
