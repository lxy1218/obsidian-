"""
第7章 面向对象 - 练习20：object类
知识点：object基类、所有类都继承自object、内置方法

题目描述：
    验证所有类都继承自object，探索object提供的方法。
"""

class MyClass:
    """一个什么都没写的空类"""
    pass


# 创建实例
obj = MyClass()

print("=== object是万物之源 ===")

# 1. 验证继承关系
print(f"MyClass 继承自 object? {issubclass(MyClass, object)}")
print(f"实例是 object 的实例? {isinstance(obj, object)}")

# 2. 查看MRO（方法解析顺序）
mro = [c.__name__ for c in MyClass.__mro__]
print(f"MRO: {mro}")

# 3. 查看从 object 继承了哪些方法
methods = [m for m in dir(obj) if not m.startswith("_")]
all_methods = dir(obj)
print(f"从object继承的方法数量: {len(all_methods)}个")

# 4. 展示常用的继承方法
common = ["__init__", "__str__", "__repr__", "__eq__", "__hash__",
          "__class__", "__new__", "__delattr__", "__setattr__"]
print(f"常用继承方法: {', '.join(common)}...")

# 5. 调用一些继承的方法
print(f"\nobj.__class__: {obj.__class__}")
print(f"obj.__class__.__name__: {obj.__class__.__name__}")
print(f"hash(obj): {hash(obj)}")
print(f"str(obj): {str(obj)}")

# 6. 连int、str、list都继承自object
print(f"\nint 继承自 object? {issubclass(int, object)}")
print(f"str 继承自 object? {issubclass(str, object)}")
print(f"list 继承自 object? {issubclass(list, object)}")

print(f"\n💡 提示：Python中一切皆对象，所有类都是object的后代")
