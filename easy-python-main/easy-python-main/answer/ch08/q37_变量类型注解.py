"""
第8章 函数进阶 - 练习37：变量类型注解
知识点：为变量添加类型注解
"""

from typing import Optional

# 1. 基本类型注解
print("=== 基本类型注解 ===")
name: str = "小明"
age: int = 18
height: float = 1.75
is_student: bool = True

print(f"name = {name} ({type(name).__name__})")
print(f"age = {age} ({type(age).__name__})")

# 2. 容器类型注解
print("=== 容器类型注解 ===")
scores: list[int] = [90, 85, 92]
info: dict[str, str] = {"name": "小明", "city": "北京"}
point: tuple[int, int] = (10, 20)

print(f"scores = {scores}")
print(f"info = {info}")

# 3. 可选类型
nickname: Optional[str] = None

# 4. 查看注解
print("=== 注解字典 ===")
for k, v in __annotations__.items():
    print(f"{k}: {v}")

# 5. 注解不强制执行
print("=== 注解不强制执行 ===")
age = "哈哈我是字符串"  # type: ignore
print(f"age = {age} ({type(age).__name__}) ← 不报错")
