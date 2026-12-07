"""
第3章 Python核心基础 - 练习3：变量（参考答案）
"""

# 定义变量存储个人信息
name = "小明"
age = 18
height = 1.75
hobby = "打代码"

# 用 f-string 打印自我介绍
print(f"大家好！我叫{name}，今年{age}岁，身高{height}米。")
print(f"我的爱好是{hobby}，很高兴认识大家！")

# 修改年龄（过了一年）
print("---一年后---")
age = age + 1

# 再次打印自我介绍
print(f"大家好！我叫{name}，今年{age}岁，身高{height}米。")
print(f"我的爱好是{hobby}，很高兴认识大家！")
