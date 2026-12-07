"""
第6章 数据容器 - 练习11：元组概述
知识点：元组的基本概念和创建
"""

weekdays = ("星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日")
print(f"一周七天: {weekdays}")
print(f"一周有 {len(weekdays)} 天")
print(f"工作日: {weekdays[:5]}")
print(f"周末: {weekdays[5:]}")
print(f"有星期八吗? {'星期八' in weekdays}")
