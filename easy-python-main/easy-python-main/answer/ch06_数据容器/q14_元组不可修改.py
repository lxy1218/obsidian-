"""
第6章 数据容器 - 练习14：元组不可修改
知识点：元组的不可变性
"""

colors = ("红", "绿", "蓝")
print(f"原始元组: {colors}")

# 尝试修改
try:
    colors[0] = "黄"
except TypeError:
    print("尝试修改: TypeError - 元组不支持修改！")

# 尝试删除
try:
    del colors[0]
except TypeError:
    print("尝试删除: TypeError - 元组不支持删除元素！")

# 尝试添加
try:
    colors.append("紫")
except AttributeError:
    print("尝试添加: AttributeError - 元组没有append方法！")

# 曲线救国
temp_list = list(colors)
temp_list[0] = "黄"
temp_list.append("紫")
new_colors = tuple(temp_list)
print(f"曲线救国: {new_colors}")
