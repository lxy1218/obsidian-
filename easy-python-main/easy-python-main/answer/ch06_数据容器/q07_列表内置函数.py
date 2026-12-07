"""
第6章 数据容器 - 练习7：列表内置函数
知识点：len/max/min/sum/sorted
"""

temperatures = [28, 32, 25, 30, 35, 27, 29]
print(f"一周温度: {temperatures}")

print(f"记录天数: {len(temperatures)}")
print(f"最高温度: {max(temperatures)}°C")
print(f"最低温度: {min(temperatures)}°C")
print(f"温度总和: {sum(temperatures)}°C")
print(f"平均温度: {round(sum(temperatures) / len(temperatures), 1)}°C")
print(f"从低到高: {sorted(temperatures)}")
print(f"从高到低: {sorted(temperatures, reverse=True)}")
print(f"原列表不变: {temperatures}")
