# 学生成绩管理系统 —— 参考答案开发指南

本文档详细说明 `q01_学生成绩管理系统.py` 参考答案的完整开发过程，便于理解每一阶段的实现思路。

---

## 1. 环境准备

| 项目 | 说明 |
|------|------|
| Python 版本 | 3.13（项目推荐的版本，Python 3.8+ 均可运行） |
| 依赖 | 仅使用标准库 `functools`、`os`，无需额外安装 |
| 运行方式 | `python q01_学生成绩管理系统.py` |

---

## 2. 项目概述

本综合大练习要求学生实现一个**学生成绩管理系统**，覆盖教程第 3～14 章的核心知识点。参考答案按三个难度梯度依次实现，最终将所有模块串联为一个可运行的整体。

```
开发顺序：
  基础篇  ──▶  进阶篇  ──▶  挑战篇  ──▶  测试代码
（增删查+异常） （面向对象+排序） （装饰器+文件+生成器）
```

---

## 3. 核心功能实现

### 3.1 ★ 基础篇：自定义异常 + 增删查函数

**目标**：用字典和列表构建最基础的学生数据管理能力。

**步骤 1：定义自定义异常类**

```python
class DuplicateStudentError(Exception):
    def __init__(self, sid):
        self.sid = sid
        super().__init__(f"学号 {sid} 已存在")
```

关键点：
- 继承 `Exception` 使其可被 `try/except` 捕获。
- 通过 `super().__init__()` 传入异常消息，确保 `str(e)` 能正确展示。

**步骤 2：实现增删查三个函数**

三者共享同一个 `records` 列表（字典列表），通过 `find_student` 实现查重与定位：

```
添加逻辑：find_student 检查 → 重复则 raise → 否则 append
查询逻辑：遍历 records → sid 匹配返回 → 否则 None
删除逻辑：find_student 定位 → list.remove
```

---

### 3.2 ★★ 进阶篇：面向对象 + 统计排序

**目标**：将字典数据重构为 `Student` 类，利用 OOP 特性增强代码内聚性。

**步骤 1：定义 Student 类，私有属性和 property**

```python
class Student:
    def __init__(self, sid, name, chinese, math, english):
        self.sid = sid
        self.name = name
        self.chinese = chinese    # → 触发 property setter

    @property
    def chinese(self):
        return self.__chinese

    @chinese.setter
    def chinese(self, value):
        self.__chinese = self._check_score(value)
```

设计考量：
- 成绩用双下划线 `__chinese` 实现名称改写（name mangling），形成私有化。
- 通过 `@property` 将赋值操作透明化：`s.chinese = 95` 就会自动走 setter 校验。
- `_check_score` 设为 `@staticmethod`，因为它不需要访问实例或类的状态，同时便于子类复用。

**步骤 2：实现 total()、average()、__str__、__lt__**

```
total()    → chinese + math + english
average()  → round(total() / 3, 2)
__str__()  → 格式化输出，average 用 :.2f 保证两位小数显示
__lt__()   → 基于 total() 比较，使 sorted() 无需指定 key 即可按总分排序
```

**步骤 3：定义 GraduateStudent 子类**

```python
class GraduateStudent(Student):
    def __init__(self, sid, name, chinese, math, english, thesis_score):
        super().__init__(sid, name, chinese, math, english)
        self.thesis_score = self._check_score(thesis_score)

    def average(self):
        return round((self.total() + self.thesis_score) / 4, 2)
```

关键点：
- 通过 `super().__init__()` 复用父类初始化逻辑。
- 仅仅重写 `average()` 方法，其他能力（`total`、`__lt__` 等）全部继承。

**步骤 4：class_statistics 统计函数**

使用两次列表推导式：
```python
totals = [s.total() for s in students]             # 提取所有总分
pass_count = len([t for t in totals if t >= 180])  # 计数及格人数
```

**步骤 5：sorted + lambda 排名 & 列表推导式筛选**

```python
sorted(students, key=lambda x: x.total(), reverse=True)  # 按总分降序
[s.name for s in students if s.total() >= 270]           # 筛选优秀学生
```

---

### 3.3 ★★★ 挑战篇：装饰器 + 文件持久化 + 生成器

**步骤 1：log_operation 装饰器**

```python
def log_operation(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[LOG] 开始执行: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"[LOG] 执行完成: {func.__name__}")
        return result
    return wrapper
```

关键点：
- `@functools.wraps(func)` 保留原函数的 `__name__`、`__doc__` 等元信息，避免被 wrapper 覆盖。
- 使用 `*args, **kwargs` 保证装饰器对任意签名的函数通用。

**步骤 2：CSV 文件读写**

```python
# 写入：with open + f-string 拼接字段
with open(filename, "w", encoding="utf-8") as f:
    for s in students:
        f.write(f"{s.sid},{s.name},{s.chinese},{s.math},{s.english}\n")

# 读取：逐行 split，捕获 FileNotFoundError 返回空列表
try:
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            sid, name, chinese, math, english = line.strip().split(",")
            students.append(Student(sid, name, int(chinese), int(math), int(english)))
except FileNotFoundError:
    return []
```

设计考量：
- `with` 语句确保文件句柄自动关闭，无需手动 `f.close()`。
- 读取时 `strip()` 去除行尾换行符，并跳过空行。
- `FileNotFoundError` 只返回空列表而不向上传播，遵循题目中"不存在则返回空列表"的约定。

**步骤 3：生成器函数**

```python
def student_generator(students):
    for s in students:
        yield s
```

`yield` 使函数返回生成器对象，数据惰性产出，在大数据量场景下可显著降低内存占用。

---

## 4. 代码结构说明

```
q01_学生成绩管理系统.py
├── import 区                     # functools, os
├── ★ 基础篇（第 13～52 行）
│   ├── DuplicateStudentError     # 自定义异常类
│   ├── add_student()             # 添加学生（字典形式）
│   ├── find_student()            # 按学号查找
│   └── remove_student()          # 按学号删除
├── ★★ 进阶篇（第 58～143 行）
│   ├── Student                   # 学生类（property / 魔法方法）
│   ├── GraduateStudent           # 研究生子类（继承 + 重写）
│   └── class_statistics()        # 统计函数
├── ★★★ 挑战篇（第 149～192 行）
│   ├── log_operation()           # 日志装饰器
│   ├── save_to_file()            # 写入 CSV
│   ├── load_from_file()          # 读取 CSV
│   └── student_generator()       # 生成器函数
└── 测试代码（第 197～268 行）    # if __name__ == "__main__"
```

---

## 5. 关键技术点解析

| 技术点 | 实现位置 | 要点 |
|--------|----------|------|
| 自定义异常 | `DuplicateStudentError` | 继承 `Exception`，传入自定义消息 |
| 私有属性 | `__chinese` 等 | 双下划线名称改写，外部无法直接访问 |
| property | `@property` + `@setter` | 赋值时自动校验，不改变调用语法 |
| 静态方法 | `_check_score` | 用 `@staticmethod`，不依赖实例状态 |
| 魔法方法 | `__str__`、`__lt__` | 控制 `print` 输出 和 `sorted` 排序行为 |
| 继承与方法重写 | `GraduateStudent` | `super().__init__()` 复用，仅重写 `average()` |
| 列表推导式 | `class_statistics`、筛选 | 一行代码替代 for 循环，可读性更好 |
| lambda 表达式 | `sorted(key=lambda ...)` | 匿名函数，灵活指定排序键 |
| 装饰器 | `log_operation` | 不修改原函数，横切关注点（日志） |
| functools.wraps | `@functools.wraps` | 保留被装饰函数的元信息 |
| with 上下文管理器 | `open(...) as f` | 自动关闭文件，防止资源泄漏 |
| 异常处理 | `try/except FileNotFoundError` | 捕获文件不存在场景，返回空列表 |
| 生成器 | `yield` | 惰性产出，内存友好 |

---

## 6. 测试方法与运行步骤

### 6.1 直接运行

```bash
cd /path/to/easy-python/answer/final_综合大练习
python q01_学生成绩管理系统.py
```

### 6.2 预期输出

运行后将依次看到三个梯度模块的输出：

```
=== ★ 基础篇 ===
添加成功: {'sid': '1001', 'name': '张三', 'chinese': 85, 'math': 92, 'english': 78}
查找到: 张三
重复添加触发异常: 学号 1001 已存在
删除结果: True

=== ★★ 进阶篇 ===
学号:1001 姓名:张三 总分:255 平均分:85.00
成绩校验触发异常: 成绩必须在0~100之间，当前值: 150
研究生平均分(含论文): 86.25
全班统计: {'总人数': 4, '全班平均分': 81.5, '最高分': 280, '最低分': 173, '及格率': 75.0}
排名:
1. 李四 总分:280
2. 王五 总分:270
3. 张三 总分:255
4. 赵六 总分:173
优秀学生: ['李四', '王五']

=== ★★★ 挑战篇 ===
[LOG] 开始执行: add_student
[LOG] 执行完成: add_student
数据已保存到 students.csv
从文件加载到 4 名学生
加载不存在的文件: []
生成器遍历: 张三 -> 李四 -> 王五 -> 赵六
```

### 6.3 逐模块测试

开发过程中可注释掉后面梯度的代码，逐个模块运行验证：

```bash
# 仅测试基础篇：注释掉进阶篇和挑战篇的测试代码
python q01_学生成绩管理系统.py

# 基础篇 + 进阶篇测试通过后，再取消注释挑战篇
python q01_学生成绩管理系统.py
```

### 6.4 CSV 文件验证

运行后会在同目录生成 `students.csv`，内容为：

```
1001,张三,85,92,78
1002,李四,95,98,87
1003,王五,90,90,90
1004,赵六,55,60,58
```
