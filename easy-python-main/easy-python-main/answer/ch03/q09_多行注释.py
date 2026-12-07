"""
第3章 Python核心基础 - 练习9：多行注释（参考答案）
"""

"""
===========================
BMI（身体质量指数）计算器
===========================
功能：根据身高和体重计算BMI值，并给出体重状态评估。
计算公式：BMI = 体重(kg) / 身高(m)²
BMI标准：
  - BMI < 18.5      → 偏瘦
  - 18.5 ≤ BMI < 24 → 正常
  - 24 ≤ BMI < 28   → 偏胖
  - BMI ≥ 28        → 肥胖
"""

# 定义个人信息
name = "小明"
height = 1.75   # 身高，单位：米
weight = 65     # 体重，单位：公斤

# 计算BMI值
bmi = weight / (height ** 2)
bmi = round(bmi, 2)  # 保留两位小数

# 判断体重状态
if bmi < 18.5:
    status = "偏瘦"
elif bmi < 24:
    status = "正常"
elif bmi < 28:
    status = "偏胖"
else:
    status = "肥胖"

# 打印结果
print("===== BMI计算器 =====")
print(f"姓名：{name}")
print(f"身高：{height}米")
print(f"体重：{weight}公斤")
print(f"BMI值：{bmi}")
print(f"体重状态：{status}")
