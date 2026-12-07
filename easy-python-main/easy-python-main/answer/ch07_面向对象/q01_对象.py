"""
第7章 面向对象 - 练习1：对象
知识点：Python中"万物皆对象"，id()、type()

题目描述：
    Python中一切数据都是对象！
    请分别对各种数据调用 id() 和 type()，并打印结果。
"""

# 定义一个函数，它本身也是对象
def say_hello():
    return "你好！"


# 要检查的各种数据
data_list = [
    42,
    3.14,
    "你好世界",
    [1, 2, 3],
    {"name": "小明"},
    True,
    None,
    say_hello,
]

print("=== Python万物皆对象 ===")
for data in data_list:
    print(f"数据: {data}")
    print(f"  类型: {type(data)}")
    print(f"  id: {id(data)}")
    print()

# 额外验证：函数也是对象，可以赋值给变量
another_ref = say_hello
print(f"say_hello 和 another_ref 是同一个对象吗？{id(say_hello) == id(another_ref)}")

# 验证：类本身也是对象！
print(f"\nint 类本身的类型: {type(int)}")
print(f"int 类本身的id: {id(int)}")
print(f"type 类本身的类型: {type(type)}")
