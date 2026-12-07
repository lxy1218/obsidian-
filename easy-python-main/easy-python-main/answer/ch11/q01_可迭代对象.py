"""
第11章 迭代器vs生成器 - 练习1：可迭代对象（参考答案）
"""

def check_iterable(obj):
    """检查对象是否为可迭代对象"""
    result = hasattr(obj, '__iter__')
    label = repr(obj)
    if result:
        print(f"{label:<20} -> 是可迭代对象 ✓")
    else:
        print(f"{label:<20} -> 不是可迭代对象 ✗")
    return result

# 准备测试对象
test_objects = [
    [1, 2, 3],
    (1, 2, 3),
    'hello',
    {'a': 1},
    {1, 2, 3},
    42,
    3.14,
    None,
    range(10),
]

# 逐个检查
print("=== 可迭代对象检查 ===")
for obj in test_objects:
    check_iterable(obj)

# 额外知识：也可以用 collections.abc.Iterable 来判断
print("\n=== 用 isinstance 方式验证 ===")
from collections.abc import Iterable
for obj in test_objects:
    label = repr(obj)
    result = isinstance(obj, Iterable)
    print(f"{label:<20} -> isinstance判断: {result}")
