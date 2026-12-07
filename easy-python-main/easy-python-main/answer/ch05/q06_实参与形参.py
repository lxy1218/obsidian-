"""
第5章 函数入门 - 练习6：实参与形参（参考答案）
"""


def calc_bmi(height, weight):
    """计算BMI指数并判断等级"""
    bmi = weight / (height ** 2)

    if bmi < 18.5:
        level = "偏瘦"
    elif bmi < 24:
        level = "正常"
    elif bmi < 28:
        level = "偏胖"
    else:
        level = "肥胖"

    print(f"身高: {height}m, 体重: {weight}kg → BMI: {bmi:.2f} → {level}")


calc_bmi(1.75, 70)   # 形参 height=1.75, weight=70 → 这里 1.75 和 70 是实参
calc_bmi(1.60, 45)   # 实参不同，结果不同
calc_bmi(1.80, 95)
