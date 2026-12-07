"""
第8章 函数进阶 - 练习4：参数打包与解包
知识点：*args 打包位置参数、**kwargs 打包关键字参数、解包
"""

# 1. 万能打印函数
def super_print(*args, **kwargs):
    """接收任意参数并打印"""
    if args:
        print("位置参数:", "、".join(str(a) for a in args))
    if kwargs:
        kw_str = ", ".join(f"{k}={v}" for k, v in kwargs.items())
        print(f"关键字参数: {kw_str}")

print("=== 万能打印函数 ===")
super_print("你好", "世界", "Python", name="小明", age=18)

# 2. 列表解包
print("=== 列表解包 ===")
nums = [1, 2, 3]
print(*nums)

# 3. 字典解包
def make_student(name, age, grade):
    print(f"学生信息: 姓名={name}, 年龄={age}, 年级={grade}")

print("=== 字典解包 ===")
info = {"name": "小明", "age": 18, "grade": "三年级"}
make_student(**info)
