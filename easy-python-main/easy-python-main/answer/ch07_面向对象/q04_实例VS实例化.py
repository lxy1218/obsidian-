"""
第7章 面向对象 - 练习4：实例VS实例化
知识点：实例化过程、实例的唯一性、id()

题目描述：
    从同一个"学生"类创建多个不同实例，验证每个实例的id不同。
"""

class Student:
    """学生类"""
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id


# 实例化：从类创建3个学生实例
stu1 = Student("小明", "001")
stu2 = Student("小红", "002")
stu3 = Student("小刚", "003")

print("=== 学生实例 ===")
for stu in [stu1, stu2, stu3]:
    print(f"姓名: {stu.name}, 学号: {stu.student_id}, id: {id(stu)}")

# 验证：每个实例都是独立的对象
print(f"\n小明 和 小红 是同一个对象吗？{stu1 is stu2}")

# 验证：赋值只是引用，不会创建新对象
stu1_ref = stu1
print(f"小明 和 小明的引用 是同一个对象吗？{stu1 is stu1_ref}")

# 即使属性相同，重新实例化也是新对象
stu4 = Student("小明", "001")
print(f"\n两个都叫小明的学生是同一个对象吗？{stu1 is stu4}")
print(f"stu1 的 id: {id(stu1)}")
print(f"stu4 的 id: {id(stu4)}")
