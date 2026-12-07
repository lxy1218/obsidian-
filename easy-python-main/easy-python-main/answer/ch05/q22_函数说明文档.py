"""
第5章 函数入门 - 练习22：函数说明文档（参考答案）
"""


def bmi_calculator(name, weight, height):
    """
    计算个人的BMI指数并判断体重状态。

    BMI（身体质量指数）= 体重(kg) / 身高(m)的平方，
    是国际上常用的衡量人体胖瘦程度的标准。

    参数:
        name (str): 姓名
        weight (float): 体重，单位为千克(kg)
        height (float): 身高，单位为米(m)

    返回:
        str: 包含姓名、BMI值和体重状态的描述字符串

    示例:
        >>> bmi_calculator("小明", 70, 1.75)
        '小明的BMI: 22.86 → 正常'
        >>> bmi_calculator("小红", 45, 1.60)
        '小红的BMI: 17.58 → 偏瘦'
    """
    bmi = weight / (height ** 2)

    # 判断体重状态
    if bmi < 18.5:
        status = "偏瘦"
    elif bmi < 24:
        status = "正常"
    elif bmi < 28:
        status = "偏胖"
    else:
        status = "肥胖"

    return f"{name}的BMI: {bmi:.2f} → {status}"


# 查看函数文档
print("=== 查看函数文档 ===")
print(bmi_calculator.__doc__)

# 调用函数测试
print("=== BMI 计算结果 ===")
print(bmi_calculator("小明", 70, 1.78))
print(bmi_calculator("小红", 45, 1.60))
print(bmi_calculator("老王", 90, 1.75))
