"""
综合大练习：学生成绩管理系统（参考答案）
"""

import functools
import os


# ============================================================
# ★ 基础篇：自定义异常 + 增删查函数
# ============================================================

class DuplicateStudentError(Exception):
    """自定义异常：学号重复时抛出"""

    def __init__(self, sid):
        self.sid = sid
        super().__init__(f"学号 {sid} 已存在")


def add_student(records, sid, name, chinese, math, english):
    """向 records 列表添加一名学生（字典形式），学号重复时抛异常"""
    # 先查重：任何一个已有记录的 sid 相同则拒绝添加
    if find_student(records, sid) is not None:
        raise DuplicateStudentError(sid)
    student = {
        "sid": sid,
        "name": name,
        "chinese": chinese,
        "math": math,
        "english": english,
    }
    records.append(student)
    
    return records


def find_student(records, sid):
    """按学号查找学生，找到返回字典，未找到返回 None"""
    for student in records:
        if student["sid"] == sid:
            return student
    return None


def remove_student(records, sid):
    """按学号删除学生，返回是否删除成功"""
    student = find_student(records, sid)
    if student is None:
        return False
    records.remove(student)
    return True


# ============================================================
# ★★ 进阶篇：面向对象 + 统计排序
# ============================================================

class Student:
    """学生类：封装学号、姓名与三科成绩"""

    def __init__(self, sid, name, chinese, math, english):
        self.sid = sid
        self.name = name
        # 通过 property 赋值，自动触发成绩范围校验
        self.chinese = chinese
        self.math = math
        self.english = english

    # ---- 私有属性 + property 校验（0~100）----
    @property
    def chinese(self):
        return self.__chinese

    @chinese.setter
    def chinese(self, value):
        self.__chinese = self._check_score(value)

    @property
    def math(self):
        return self.__math

    @math.setter
    def math(self, value):
        self.__math = self._check_score(value)

    @property
    def english(self):
        return self.__english

    @english.setter
    def english(self, value):
        self.__english = self._check_score(value)

    @staticmethod
    def _check_score(value):
        """静态方法：校验成绩合法性"""
        if not (0 <= value <= 100):
            raise ValueError(f"成绩必须在0~100之间，当前值: {value}")
        return value

    def total(self):
        """返回三科总分"""
        return self.chinese + self.math + self.english

    def average(self):
        """返回三科平均分（保留2位小数）"""
        return round(self.total() / 3, 2)

    def __str__(self):
        return (f"学号:{self.sid} 姓名:{self.name} "
                f"总分:{self.total()} 平均分:{self.average():.2f}")

    def __lt__(self, other):
        """按总分比较大小，使 Student 对象可直接排序"""
        return self.total() < other.total()


class GraduateStudent(Student):
    """研究生类：在本科生基础上增加论文成绩"""

    def __init__(self, sid, name, chinese, math, english, thesis_score):
        super().__init__(sid, name, chinese, math, english)
        self.thesis_score = self._check_score(thesis_score)

    def average(self):
        """方法重写：平均分 = (三科总分 + 论文成绩) / 4"""
        return round((self.total() + self.thesis_score) / 4, 2)


def class_statistics(students):
    """统计全班成绩信息，返回统计字典"""
    n = len(students)
    totals = [s.total() for s in students]  # 列表推导式提取总分
    # 及格率：总分180分以上的人数占比（用百分比数值表示，保留2位小数）
    pass_count = len([t for t in totals if t >= 180])
    return {
        "总人数": n,
        "全班平均分": round(sum(totals) / n / 3, 2),
        "最高分": max(totals),
        "最低分": min(totals),
        "及格率": round(pass_count / n * 100, 2),
    }


# ============================================================
# ★★★ 挑战篇：装饰器 + 文件持久化 + 生成器
# ============================================================

def log_operation(func):
    """日志装饰器：在增删操作前后打印日志"""

    @functools.wraps(func)  # 保留原函数的元信息（函数名、文档字符串）
    def wrapper(*args, **kwargs):
        print(f"[LOG] 开始执行: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"[LOG] 执行完成: {func.__name__}")
        return result

    return wrapper


def save_to_file(students, filename):
    """将学生数据写入 CSV 文件，每行：学号,姓名,语文,数学,英语"""
    # with 语句确保文件写完自动关闭
    with open(filename, "w", encoding="utf-8") as f:
        for s in students:
            f.write(f"{s.sid},{s.name},{s.chinese},{s.math},{s.english}\n")


def load_from_file(filename):
    """从 CSV 文件读取学生数据，返回 Student 对象列表；文件不存在返回空列表"""
    students = []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:  # 跳过空行
                    continue
                sid, name, chinese, math, english = line.split(",")
                students.append(Student(sid, name, int(chinese),
                                        int(math), int(english)))
    except FileNotFoundError:
        # 文件不存在不算错误，按约定返回空列表
        return []
    return students


def student_generator(students):
    """生成器：惰性逐个产出学生对象，节省内存"""
    for s in students:
        yield s


# ============================================================
# 测试代码：依次演示三个梯度
# ============================================================

if __name__ == "__main__":
    # ---------- ★ 基础篇 ----------
    print("=== ★ 基础篇 ===")
    records = []
    stu = add_student(records, "1001", "张三", 85, 92, 78)
    print(f"添加成功: {stu}")
    add_student(records, "1002", "李四", 95, 98, 87)

    found = find_student(records, "1001")
    print(f"查找到: {found['name']}")

    try:
        add_student(records, "1001", "重复同学", 60, 60, 60)
    except DuplicateStudentError as e:
        print(f"重复添加触发异常: {e}")

    print(f"删除结果: {remove_student(records, '1002')}")

    # ---------- ★★ 进阶篇 ----------
    print("\n=== ★★ 进阶篇 ===")
    s1 = Student("1001", "张三", 85, 92, 78)
    s2 = Student("1002", "李四", 95, 98, 87)
    s3 = Student("1003", "王五", 90, 90, 90)
    s4 = Student("1004", "赵六", 55, 60, 58)
    students = [s1, s2, s3, s4]

    print(s1)  # 触发 __str__

    # 成绩越界校验
    try:
        s1.chinese = 150
    except ValueError as e:
        print(f"成绩校验触发异常: {e}")

    # 继承与方法重写
    g1 = GraduateStudent("2001", "钱研", 88, 90, 85, 82)
    print(f"研究生平均分(含论文): {g1.average():.2f}")

    print(f"全班统计: {class_statistics(students)}")

    # sorted + lambda 按总分降序排名
    print("排名:")
    for rank, s in enumerate(sorted(students, key=lambda x: x.total(),
                                    reverse=True), 1):
        print(f"{rank}. {s.name} 总分:{s.total()}")

    # 列表推导式筛选优秀学生（总分 >= 270）
    excellent = [s.name for s in students if s.total() >= 270]
    print(f"优秀学生: {excellent}")

    # ---------- ★★★ 挑战篇 ----------
    print("\n=== ★★★ 挑战篇 ===")

    # 用 @语法糖 装饰增删函数并调用
    @log_operation
    def logged_add(records, sid, name, chinese, math, english):
        return add_student(records, sid, name, chinese, math, english)

    logged_add(records, "1003", "王五", 90, 90, 90)

    filename = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "students.csv")
    save_to_file(students, filename)
    print(f"数据已保存到 students.csv")

    loaded = load_from_file(filename)
    print(f"从文件加载到 {len(loaded)} 名学生")

    # 加载不存在的文件，应返回空列表而非报错
    print(f"加载不存在的文件: {load_from_file('not_exist.csv')}")

    # 生成器惰性遍历
    names = " -> ".join(s.name for s in student_generator(loaded))
    print(f"生成器遍历: {names}")
