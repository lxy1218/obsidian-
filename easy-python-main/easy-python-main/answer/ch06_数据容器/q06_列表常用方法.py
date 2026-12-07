"""
第6章 数据容器 - 练习6：列表常用方法
知识点：append/insert/pop/remove/sort/reverse
"""

scores = [78, 92, 65, 88, 95, 72, 85]
print(f"原始成绩: {scores}")

scores.append(90)
print(f"添加90后: {scores}")

scores.insert(3, 100)
print(f"插入100后: {scores}")

scores.remove(65)
print(f"删除65后: {scores}")

popped = scores.pop(0)
print(f"弹出的成绩: {popped}, 剩余: {scores}")

scores.sort()
print(f"排序后: {scores}")

scores.reverse()
print(f"反转后: {scores}")

print(f"成绩88出现了 {scores.count(88)} 次")

scores.clear()
print(f"清空后: {scores}")
