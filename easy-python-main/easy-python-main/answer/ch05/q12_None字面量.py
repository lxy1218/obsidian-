"""
第5章 函数入门 - 练习12：None字面量（参考答案）
"""


def find_index(lst, target):
    """在列表中查找目标元素，找到返回索引，找不到返回 None"""
    for i in range(len(lst)):
        if lst[i] == target:
            return i
    return None


fruits = ["苹果", "香蕉", "芒果", "橘子", "葡萄"]

# 查找 "芒果"
result = find_index(fruits, "芒果")
if result is not None:
    print(f"在水果列表中查找'芒果': 找到了！位置是第 {result} 个（索引={result}）")
else:
    print("在水果列表中查找'芒果': 没找到，返回了 None")

# 查找 "榴莲"
result = find_index(fruits, "榴莲")
if result is not None:
    print(f"在水果列表中查找'榴莲': 找到了！位置是第 {result} 个（索引={result}）")
else:
    print("在水果列表中查找'榴莲': 没找到，返回了 None")
