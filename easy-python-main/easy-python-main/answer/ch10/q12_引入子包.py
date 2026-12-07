"""
第10章 模块与包 - 练习12：引入子包
知识点：多层嵌套的包结构，导入子包中的函数

题目描述：
    创建多层嵌套的包结构并导入子包中的函数。
"""

import os
import sys

# ============================================================
# 创建 school 包结构
# ============================================================
# school/
# ├── __init__.py
# ├── students/
# │   ├── __init__.py
# │   └── info.py        # get_student(name)
# └── teachers/
#     ├── __init__.py
#     └── info.py         # get_teacher(name)
# ============================================================

current_dir = os.path.dirname(os.path.abspath(__file__))
school_dir = os.path.join(current_dir, "school")

# 创建目录结构
for sub in ["students", "teachers"]:
    os.makedirs(os.path.join(school_dir, sub), exist_ok=True)

# school/__init__.py
with open(os.path.join(school_dir, "__init__.py"), "w", encoding="utf-8") as f:
    f.write('"""school 学校管理包"""\n')

# school/students/__init__.py
with open(os.path.join(school_dir, "students", "__init__.py"), "w", encoding="utf-8") as f:
    f.write('"""学生子包"""\nfrom .info import get_student\n')

# school/students/info.py
with open(os.path.join(school_dir, "students", "info.py"), "w", encoding="utf-8") as f:
    f.write('''"""学生信息模块"""

# 模拟学生数据库
_students = {
    "小明": {"name": "小明", "grade": "三年级", "score": 95},
    "小红": {"name": "小红", "grade": "四年级", "score": 88},
}

def get_student(name):
    """获取学生信息"""
    return _students.get(name, {"error": f"找不到学生: {name}"})
''')

# school/teachers/__init__.py
with open(os.path.join(school_dir, "teachers", "__init__.py"), "w", encoding="utf-8") as f:
    f.write('"""教师子包"""\nfrom .info import get_teacher\n')

# school/teachers/info.py
with open(os.path.join(school_dir, "teachers", "info.py"), "w", encoding="utf-8") as f:
    f.write('''"""教师信息模块"""

# 模拟教师数据库
_teachers = {
    "王老师": {"name": "王老师", "subject": "数学", "years": 10},
    "李老师": {"name": "李老师", "subject": "语文", "years": 8},
}

def get_teacher(name):
    """获取教师信息"""
    return _teachers.get(name, {"error": f"找不到老师: {name}"})
''')

print("✅ school 包创建完成！\n")

# ============================================================
# 导入并测试
# ============================================================
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

print("=== 导入子包 ===\n")

# 方式1: 从子包的模块中导入函数
print("方式1: from school.students.info import get_student")
from school.students.info import get_student
student = get_student("小明")
print(f"  学生信息: {student}")
print()

# 方式2: 从子包的模块中导入函数
print("方式2: from school.teachers.info import get_teacher")
from school.teachers.info import get_teacher
teacher = get_teacher("王老师")
print(f"  老师信息: {teacher}")
print()

# 方式3: 利用子包 __init__.py 中的导入
print("方式3: from school.students import get_student (通过__init__.py)")
from school.students import get_student
print(f"  学生信息: {get_student('小红')}")
print()

# 绝对导入 vs 相对导入
print("=" * 50)
print("💡 绝对导入 vs 相对导入：\n")
print("  绝对导入（在主程序中使用）：")
print("    from school.students.info import get_student")
print()
print("  相对导入（在包内部模块之间使用）：")
print("    from .info import get_student       # 同一个包")
print("    from ..teachers import get_teacher   # 上一级的兄弟包")
print()
print("  💡 建议：优先使用绝对导入，更清晰易读")
