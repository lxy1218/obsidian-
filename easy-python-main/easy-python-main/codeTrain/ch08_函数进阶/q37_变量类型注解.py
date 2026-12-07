"""
第8章 函数进阶 - 练习37：变量类型注解
知识点：为变量添加类型注解

题目描述：
    Python 3.6+ 支持变量类型注解，用于提示变量的预期类型。
    注解不强制执行，但有助于代码可读性和 IDE 提示。

    1. 基本类型注解：
       - name: str = "小明"
       - age: int = 18
       - height: float = 1.75
       - is_student: bool = True
    2. 容器类型注解（用 list, dict, tuple）：
       - scores: list[int] = [90, 85, 92]
       - info: dict[str, str] = {"name": "小明", "city": "北京"}
       - point: tuple[int, int] = (10, 20)
    3. 可选类型（用 Optional 或 X | None）：
       - from typing import Optional
       - nickname: Optional[str] = None
    4. 用 __annotations__ 查看当前模块的所有注解
    5. 演示：注解不影响运行（给 age 赋值字符串也不报错）

预期输出示例：
    === 基本类型注解 ===
    name = 小明 (str)
    age = 18 (int)
    === 容器类型注解 ===
    scores = [90, 85, 92]
    info = {'name': '小明', 'city': '北京'}
    === 注解字典 ===
    name: <class 'str'>
    age: <class 'int'>
    ...
    === 注解不强制执行 ===
    age = 哈哈我是字符串 (str) ← 不报错
"""

# TODO: 你的代码写在这里
