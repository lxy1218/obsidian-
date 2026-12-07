"""
第6章 数据容器 - 练习15：元组常用方法
知识点：count() 和 index() 方法
"""

scores = (88, 92, 78, 92, 65, 92, 85, 78, 90, 92)
print(f"成绩记录: {scores}")

print(f"成绩92出现了 {scores.count(92)} 次")
print(f"成绩100出现了 {scores.count(100)} 次")
print(f"成绩92第一次出现在索引: {scores.index(92)}")
print(f"从索引2开始，92出现在索引: {scores.index(92, 2)}")

try:
    scores.index(99)
except ValueError:
    print("查找99: ValueError - 成绩99不存在！")
